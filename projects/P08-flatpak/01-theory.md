# Déployer une application et son runtime

RPM et DNF gèrent des paquets et fichiers de la distribution. Flatpak déploie des références OSTree. Une référence d’application a la forme `app/ID/ARCH/BRANCHE`, et une référence de runtime commence par `runtime/`. Le remote associe un nom à une URL et à une clé. Branche et runtime répondent à deux questions différentes : quelle lignée déployer pour l’application, et quelles bibliothèques et outils fournir à son processus sous `/usr`. L’application voit son propre contenu sous `/app`.

Un remote OSTree stocke des objets adressés par contenu. Un commit donne un état et une référence le désigne. Une mise à jour déplace la référence vers un autre commit pris en charge par la signature. Dans ce lab, v1 et v2 ont les mêmes identifiants et une branche stable commune. Le runtime original Minimal contient un petit témoin exécutable. Les applications sont des binaires statiques x86_64 et se vérifient en terminal. On exerce le lien déclaré au runtime sans dépendre d’un SDK, d’un portail graphique ou d’un remote public.

```mermaid
flowchart LR
    W["Remote : URL et clé approuvée"] --> O["OSTree : refs, commits et objets"]
    O --> P["Application /app"]
    O --> R["Runtime /usr"]
    P --> S["Processus sandboxé"]
    R --> S
```

Une installation utilisateur écrit dans l’emplacement utilisateur Flatpak. Une installation système écrit sous `/var/lib/flatpak` et nécessite un droit d’administration pour les opérations de déploiement. Le processus d’une application système se lance sous le compte utilisateur. Les remotes et logiciels homonymes peuvent coexister, d’où l’importance de choisir explicitement une portée. Les permissions déclarées de la sandbox déterminent l’accès aux ressources de l’hôte. Vérifier avec `flatpak info --show-permissions`. Ne donner que les accès réellement nécessaires. [Référence Flatpak](https://docs.flatpak.org/en/latest/flatpak-command-reference.html)
