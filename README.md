# Harman Kardon AVR-171 · correctifs V002.23

Correctifs communautaires expérimentaux pour un AVR-171 fonctionnant avec la mise à jour USB AVR-1710 V002.23. Le dépôt fournit les différences binaires et un outil Python 3 pour les appliquer à une copie de la mise à jour d’origine.

## Installer directement depuis une Release

Le plus simple est de télécharger **[le firmware prêt à installer dans les Releases](https://github.com/SupraDolph/harman-kardon-avr171-firmware/releases/tag/v002.23-community.1)**. Sous **Assets**, choisir `AVR1710_USBV002_23.fw`. Ce fichier contient déjà les correctifs ARC/CEC et d’affichage AirPlay/DLNA. Python et la génération manuelle sont facultatifs.

> **Risque de brick.** Une image incompatible ou une coupure pendant l’écriture peut empêcher l’ampli de redémarrer. Le guide constructeur V002.23 vise l’AVR-1710. Le retour matériel de ce projet concerne un AVR-171 sur lequel cette mise à jour constructeur avait déjà été appliquée. Si le modèle ou la révision est incertain, arrêtez-vous avant de lancer l’écriture. Le projet ne dispose pas d’une procédure de récupération validée.

1. **Avant de commencer**, photographiez les réglages des enceintes (distances, niveaux), les affectations d’entrées et les présélections radio. Le guide constructeur indique que la mise à jour efface les réglages. Gardez une copie séparée du firmware constructeur : le fichier modifié porte le même nom pour la clé USB.
2. **Vérifiez le fichier téléchargé.** Taille : **6 291 456 octets**. SHA-256 de la Release `v002.23-community.1` : `a0edbcc8fa5b0bbe7194a299f9141ab96613db615d725e3f1d89b7c6c412e213`. Sur macOS, utilisez `shasum -a 256 AVR1710_USBV002_23.fw` ; sous Linux, `sha256sum AVR1710_USBV002_23.fw` ; sous Windows PowerShell, `Get-FileHash .\AVR1710_USBV002_23.fw -Algorithm SHA256`. En cas de différence, ne lancez pas la mise à jour.
3. **Préparez la clé USB.** Prévoyez au moins 256 Mo disponibles. Copiez le fichier vérifié à la racine, seul à cet emplacement, puis éjectez proprement la clé. Branchez-la sur le port USB en façade.
4. **Sur l’ampli**, ouvrez `OSD/MENU → System Setup → Software Update`. Prévoyez environ dix minutes et une alimentation stable. Si l’appareil ne reconnaît pas le fichier ou signale une erreur avant l’écriture, arrêtez-vous. Confirmez avec `OK to continue` uniquement lorsque vous êtes prêt.
5. **Pendant l’écriture, ne coupez pas le courant, ne retirez pas la clé et ne manipulez pas l’ampli.** L’extinction et le redémarrage automatiques font partie de la procédure. Attendez **UPGRADE SUCCESS** et le retour en FM. Éteignez ensuite l’ampli, retirez la clé, rallumez-le et restaurez les réglages. Si le message de succès n’apparaît pas, le seul dépassement des dix minutes ne justifie pas de couper l’alimentation.

## Variantes disponibles

| Variante | Modification | Validation |
| --- | --- | --- |
| `arc` | Le gestionnaire ARC conserve le résultat réel de la mise en file d’une commande CEC. Il peut ainsi détecter un refus d’envoi au lieu de déclarer un succès. | L’ampli du contributeur fonctionne avec le correctif. L’effet sur les pertes intermittentes après veille demande du recul. |
| `arc-airplay-dlna` | Inclut `arc`. En lecture AirPlay et en lecture DLNA pilotée à distance, la façade sélectionne le titre et affiche le temps de lecture disponible. | Le contributeur rapporte un fonctionnement satisfaisant. Aucun autre modèle ou révision matérielle n’a été validé dans ce projet. |

## Ce qui change au quotidien

Le correctif CEC cible la négociation du retour audio ARC, notamment lors du passage d’AirPlay à la TV. Il conserve le contrôle de topologie HDMI et le protocole ARC d’origine. Il ne rajoute ni eARC ni nouvelle tentative automatique.

Le correctif de façade exploite les métadonnées reçues par l’ampli. Avec la diffusion intégrée d’Apple Musique, le HK reçoit le titre et le temps. Avec la redirection de toute la sortie audio de macOS, on a observé un compteur à 00:00 et aucune information de piste. Pour Symfonium, le projet [AirBridge](https://github.com/SupraDolph/airbridge) assure la transmission des métadonnées vers AirPlay. La variante DLNA porte sur l’affichage pendant la lecture. La commande Pause de certains contrôleurs reste un problème distinct.

## Générer une image

Il faut Python 3 et le fichier constructeur `AVR1710_USBV002_23.fw`, de 6 291 456 octets. SHA-256 attendu :

```text
396f14e3aea394685647b5a366107fd7e4150283a2c42a04428c955ce3cdf34b
```

Depuis la racine du dépôt :

```sh
python3 patch.py arc-airplay-dlna "/chemin/AVR1710_USBV002_23.fw" AVR1710-custom.fw
```

Pour la seule correction ARC, remplacer `arc-airplay-dlna` par `arc`. L’outil vérifie l’empreinte d’entrée, les octets à modifier et l’empreinte finale avant d’écrire un nouveau fichier. Les empreintes des deux variantes figurent dans [patches.json](patches.json).

Il s’agit d’une modification indépendante de Harman Kardon. Une empreinte correcte confirme que le fichier reproduit la variante publiée. Elle ne garantit pas la compatibilité avec un autre ampli. La procédure de récupération après un échec de mise à jour n’a pas été validée ici.
