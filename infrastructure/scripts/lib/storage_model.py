"""Politique de stockage EX200. Les lectures système sont fournies par storage_probe."""
import re
from uuid import UUID

DISKS = {"storage_a": 1, "storage_b": 2}
BYTES = 8 * 1024**3
MAJMIN = re.compile(r"[0-9]+:[0-9]+")
NAME = re.compile(r"ex200-[a-z0-9-]+")
BY_ID = re.compile(r"/dev/disk/by-id/[A-Za-z0-9_.:+-]+")
FORMATS = {"vfat", "ext4", "xfs", "swap", "LVM2_member", "gpt", "PMBR"}


def require(condition, label):
    if not condition:
        raise ValueError(label)


def uuid(text):
    return str(UUID(text))


def closure(starts, neighbours):
    seen = set()
    todo = list(starts)
    while todo:
        current = todo.pop()
        if current not in seen:
            seen.add(current)
            todo.extend(neighbours[current])
    return seen


def signatures(entries):
    require(isinstance(entries, list), "Liste de signatures requise")
    result = []
    for row in entries:
        kind, identifier = row["type"], row["uuid"]
        require(kind in FORMATS and isinstance(identifier, str), f"Signature étrangère ou illisible : {kind}")
        result.append((kind, identifier.lower()))
    return sorted(result)


def index(items, key, label):
    result = {key(item): item for item in items}
    require(len(items) == len(result), f"Identité dupliquée : {label}")
    return result


def identifiers_unique(nodes, selected):
    for field in ("uuid", "label", "partuuid"):
        seen = {}
        for devno, node in nodes.items():
            value = node.get(field, "")
            if value:
                key = value if field == "label" else value.lower()
                seen.setdefault(key, set()).add(devno)
        require(not any(len(owners) > 1 and owners & selected for owners in seen.values()),
                f"Identifiant {field} ambigu pour un périphérique de lab")


def hardware(inventory, observed, lab, dmi, role="server01"):
    require(role in {"server01", "exam01"} and inventory["schema"] == 1
            and inventory["lab_id"] == lab and inventory["role"] == role
            and uuid(inventory["dmi_uuid"]) == uuid(dmi), "Inventaire d’une autre instance ou version")
    disks, snapshot = inventory["disks"], inventory["snapshot"]
    require(set(disks) == set(DISKS), "Deux disques d’exercice inventoriés sont requis")
    media = {uuid(d["media_uuid"]) for d in disks.values()}
    require(len(media) == len(DISKS) and set(map(uuid, snapshot["media_uuids"])) == media
            and snapshot["restore_tested"] is True and snapshot["name"].strip(),
            "Snapshot vérifié couvrant exactement les deux médias requis")

    nodes, protected = observed["nodes"], set(observed["system"])
    require(nodes and protected and protected <= nodes.keys(), "Disques du système indéterminés")
    parents = {key: set(node["parents"]) for key, node in nodes.items()}
    children = {key: set() for key in nodes}
    for child, keys in parents.items():
        for key in keys:
            children[key].add(child)
    system = closure(closure(protected, parents), children)
    device_ids = {}
    for ref, port in DISKS.items():
        disk = disks[ref]
        link, recorded = disk["by_id"], disk["devno"]
        devno = observed["by_id"].get(link, "") if role == "exam01" else recorded
        require(BY_ID.fullmatch(link) and MAJMIN.fullmatch(recorded) and MAJMIN.fullmatch(devno) and
                disk["controller"] == "SATA" and disk["port"] == port
                and re.search(rf"-ata-{port + 1}(?:[.]0)?$", disk["id_path"])
                and disk["serial"].strip() and disk["bytes"] == BYTES, "Inventaire de disque incomplet ou inattendu")
        require(observed["by_id"].get(link) == devno and devno in nodes and devno not in system,
                "Lien stable, major:minor ou ascendance système incompatible")
        node = nodes[devno]
        require(node["type"] == "disk" and not parents[devno] and node["bytes"] == disk["bytes"]
                and node["id_path"] == disk["id_path"] and node["serial"] == disk["serial"],
                "Port, série, type ou capacité incompatible")
        device_ids[ref] = devno
    require(len(set(device_ids.values())) == 2, "Les deux rôles résolvent le même disque")
    return device_ids, parents, children


def stage_objects(stage, observed, device_ids):
    nodes = observed["nodes"]
    objects = index(stage["objects"], lambda item: item["ref"], "objet approuvé")
    require(set(DISKS) <= objects.keys(), "État des deux disques requis")
    require(all(objects[ref]["kind"] == "disk" for ref in DISKS), "Type de disque incompatible")
    require(all(NAME.fullmatch(ref) for ref in objects.keys() - DISKS.keys()), "Référence de lab requise")
    actual_lvs = index(observed["lvs"], lambda item: (item["vg"], item["name"]), "LV")
    for ref, item in objects.items():
        kind = item["kind"]
        if ref in DISKS:
            continue
        if kind == "part":
            parent = device_ids[item["disk"]]
            choices = [key for key, node in nodes.items() if node["type"] == "part" and
                       node["parents"] == [parent] and node["number"] == item["number"]]
            require(len(choices) == 1 and uuid(nodes[choices[0]]["partuuid"]) == uuid(item["partuuid"]),
                    "Partition, parent, numéro ou PARTUUID incompatible")
            device_ids[ref] = choices[0]
        elif kind == "lvm":
            row = actual_lvs[(item["vg"], item["name"])]
            require(row["uuid"] == item["lv_uuid"] and row["devno"] in nodes
                    and row["segments"] == {"linear"}, "Identité, activation ou segments LV incompatibles")
            device_ids[ref] = row["devno"]
        else:
            raise ValueError(f"Type d’objet inconnu : {kind}")
    require(len(set(device_ids.values())) == len(objects), "Objets approuvés en alias")
    return objects


def check_lvm(stage, observed, objects, device_ids, parents):
    allowed_nodes = set(device_ids.values())
    pv_expect = index(stage["pvs"], lambda row: row["ref"], "PV approuvé")
    vg_expect = index(stage["vgs"], lambda row: row["name"], "VG approuvé")
    real_pvs = index([p for p in observed["pvs"] if p["devno"] in allowed_nodes or p["vg"] in vg_expect],
                     lambda row: row["devno"], "PV")
    require(set(real_pvs) == {device_ids[ref] for ref in pv_expect}, "PV inconnu ou membre VG étranger")
    real_vgs = index([v for v in observed["vgs"] if v["name"] in vg_expect], lambda row: row["name"], "VG")
    for ref, pv in pv_expect.items():
        node = real_pvs[device_ids[ref]]
        require(objects[ref]["kind"] in {"disk", "part"} and pv["uuid"] == node["uuid"] and
                pv["vg"] == node["vg"] and (not pv["vg"] or pv["vg"] in vg_expect),
                "PV rattaché à un VG étranger ou UUID PV divergent")
        if pv["vg"]:
            require(node["vg_uuid"] == vg_expect[pv["vg"]]["uuid"], "UUID VG du PV divergent")
    real_lvs = [row for row in observed["lvs"] if row["vg"] in vg_expect or row["devno"] in allowed_nodes]
    lv_ids = {device_ids[ref] for ref, obj in objects.items() if obj["kind"] == "lvm"}
    require({row["devno"] for row in real_lvs} == lv_ids, "LV absent, inactif ou étranger")
    for name, vg in vg_expect.items():
        real = real_vgs[name]
        pv_members = {device_ids[p["ref"]] for p in pv_expect.values() if p["vg"] == name}
        lv_members = [row for row in real_lvs if row["vg"] == name]
        require(NAME.fullmatch(name) and real["uuid"] == vg["uuid"]
                and real["pv_count"] == len(pv_members) and pv_members and real["lv_count"] == len(lv_members)
                and real["pe_bytes"] == vg["pe_bytes"] and real["missing"] == 0,
                "Topologie ou identité du VG incompatible")
        for row in lv_members:
            require(row["vg_uuid"] == real["uuid"] and parents[row["devno"]]
                    and parents[row["devno"]] <= pv_members, "Ascendance du LV étrangère au VG")


def validate(inventory, observed, lab, dmi, idle=None):
    device_ids, parents, children = hardware(inventory, observed, lab, dmi)
    stage, nodes = inventory["stage"], observed["nodes"]
    require(stage["name"].strip(), "Nom d’état approuvé requis")
    objects = stage_objects(stage, observed, device_ids)
    exercise = closure({device_ids[ref] for ref in DISKS}, children)
    require(exercise == set(device_ids.values()), "Périphérique ou dépendance non inventoriés")
    identifiers_unique(nodes, exercise)
    check_lvm(stage, observed, objects, device_ids, parents)
    result = {}
    for ref, item in objects.items():
        devno = device_ids[ref]
        node = nodes[devno]
        require(node["type"] == item["kind"] and node["bytes"] == item["bytes"], "Type ou taille objet divergente")
        require(signatures(node["signatures"]) == signatures(item["signatures"]), "Signatures non approuvées")
        pv_signature = any(sig["type"] == "LVM2_member" for sig in node["signatures"])
        require(pv_signature == any(p["ref"] == ref for p in stage["pvs"]), "Signature PV sans identité LVM approuvée")
        if item["kind"] == "disk":
            require(node["table"] == item["table"] and node["table"] in {"", "gpt"}, "Table non approuvée")
        mounts = [row for row in observed["mounts"] if row["devno"] == devno]
        swap = devno in observed["swaps"]
        require(isinstance(item["swap"], bool) and swap == item["swap"], "État swap inattendu")
        wanted = item["mount"]
        if wanted is None:
            require(not mounts, "Objet monté hors du contrat")
        else:
            require(len(mounts) == 1 and wanted["target"].startswith("/mnt/ex200-") and mounts[0]["root"] == "/"
                    and sum(row["target"] == wanted["target"] for row in observed["mounts"]) == 1
                    and mounts[0]["target"] == wanted["target"] and mounts[0]["type"] == wanted["type"]
                    and set(wanted["options"]) <= set(mounts[0]["options"]), "Source, type ou options de montage divergents")
        result[ref] = {**node, "devno": devno, "ref": ref, "mounts": mounts, "swap": swap}
    if idle:
        target = device_ids[idle]
        members = closure({target}, children)
        require(not any(row["devno"] in members for row in observed["mounts"])
                and not (set(observed["swaps"]) & members), "Cible ou descendant monté ou swap actif")
        require(not any(set(node["holders"]) - members for key, node in nodes.items() if key in members),
                "Dépendance étrangère sur la cible")
        require(not children[target] and all(p["ref"] != idle or not p["vg"] for p in stage["pvs"]),
                "La cible possède une dépendance ou appartient à un VG")
    return result
