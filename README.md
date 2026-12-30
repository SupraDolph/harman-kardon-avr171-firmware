# Harman Kardon AVR-171 · V3.5 Nuit

Firmware communautaire expérimental basé sur la mise à jour USB AVR-1710 V002.23. La V3.5 réunit les correctifs HDMI ARC/CEC, la surveillance du lecteur DLNA et une nouvelle interface musicale pour DLNA et AirPlay. Les affichages de diagnostic ont été retirés de la TV et de la façade.

**[Télécharger la V3.5 Nuit](https://github.com/SupraDolph/harman-kardon-avr171-firmware/releases/tag/v002.23-community.3.5)** · [Installation USB](#installation-usb) · [Reproduire le firmware](#reproduire-le-firmware)

<a href="https://ko-fi.com/supradolph"><img src="https://storage.ko-fi.com/cdn/kofi2.png" height="36" alt="Soutenir le projet sur Ko-fi"></a>

> [!WARNING]
> **Risque de blocage définitif de l’ampli.** Harman Kardon réserve la mise à jour d’origine à l’AVR-1710. Le retour matériel de ce projet concerne un seul AVR-171 qui utilisait déjà ce firmware constructeur. La compatibilité avec d’autres appareils ou révisions et la stabilité à long terme restent à confirmer. Aucune procédure de récupération après échec n’a été validée. En cas de doute sur le modèle ou le firmware de départ, ne lancez pas la mise à jour.

## Interface Nuit

| Lecture DLNA | Pause AirPlay |
| --- | --- |
| ![Lecture DLNA avec titre, artiste, album, durée et jauge bleue](docs/nuit-dlna.png) | ![AirPlay en pause avec le temps écoulé](docs/nuit-airplay.png) |

*Aperçus simulés avec les polices du firmware. Le bleu RVB pur (`#0000FF`) des aperçus est une approximation visuelle de la teinte observée sur la TV. Le cadrage et la couleur peuvent varier.*

La TV affiche la source en bleu sur fond noir, puis le titre, l’artiste et l’album en blanc. La façade indique le titre et le temps de lecture quand la source les transmet. Dans Apple Musique, utilisez le sélecteur AirPlay de l’application. La redirection de toute la sortie audio de macOS peut laisser le compteur à `00:00` sans titre. [AirBridge](https://github.com/SupraDolph/airbridge) permet aussi de transmettre les métadonnées vers AirPlay.

La jauge de 24 segments apparaît quand la durée reçue est cohérente et inférieure à une heure. En DLNA, l’arrivée tardive du titre en début de piste ne fait plus systématiquement disparaître la durée. Si le total manque ou paraît périmé, seul le temps écoulé reste visible. Une pause signalée par le lecteur masque la jauge et affiche `PAUSE`.

## Correctifs intégrés

| Fonction | Comportement et limites |
| --- | --- |
| HDMI CEC et ARC | L’ampli tient compte d’un refus de mise en file d’une commande CEC. Si la synchronisation est détectée dans les 30 secondes suivant la confirmation ARC, l’ampli surveille ensuite sa perte. Il peut tenter une relance après 5 secondes de perte continue tant que la source TV et la liaison restent actives. Le protocole reste ARC. |
| Lecture DLNA | En cas de position figée avec lecteur occupé ou d’absence répétée de réponse pendant au moins 45 secondes, l’ampli peut réinitialiser le module réseau BridgeCo. Cette tentative supplémentaire est limitée à une par démarrage du microcontrôleur. Les services réseau peuvent être interrompus et la piste peut nécessiter une relance manuelle. |
| Pause locale | La commande de l’ampli peut être transmise depuis la vue de navigation. Si le lecteur est occupé, l’ampli conserve la demande jusqu’à 1,5 seconde. Une pause reconnue maintient la source DLNA. Une application qui pilote directement le BridgeCo peut toujours rencontrer des refus de pause. |

La V3.5 ne remplace ni le logiciel du BridgeCo ni celui du DSP. Elle n’ajoute pas la lecture native d’Opus, l’affichage des pochettes ou l’eARC. Les limites des réponses UPnP `GetMute` et `GetVolume` restent présentes.

## Installation USB

La [préversion V3.5](https://github.com/SupraDolph/harman-kardon-avr171-firmware/releases/tag/v002.23-community.3.5) contient le fichier prêt à installer. Aucune étape de génération ni installation des versions intermédiaires n’est nécessaire pour obtenir le fichier complet.

1. Photographiez les réglages des enceintes, les affectations d’entrées et les présélections radio. Le constructeur indique que la mise à jour efface les réglages. Conservez séparément le fichier d’origine et la dernière version fonctionnelle.
2. Sous **Assets**, téléchargez `AVR1710_USBV002_23.fw` et `SHA256SUMS`. Les archives **Source code** contiennent le projet. Toutes les images USB portent le même nom et conservent le numéro V002.23. Vérifiez donc la taille de **6 291 456 octets** et l’empreinte ci-dessous.
3. Utilisez une clé USB disposant d’au moins 256 Mo libres. Placez uniquement le fichier `.fw` à la racine. Vérifiez aussi l’empreinte de cette copie avant d’éjecter proprement la clé. **Au moindre écart, arrêtez-vous.**
4. Branchez la clé en façade. Ouvrez `OSD/MENU → System Setup → Software Update`. Prévoyez une alimentation stable et environ dix minutes. Si l’image est refusée ou qu’une erreur apparaît avant l’écriture, ne forcez pas. Confirmez avec `OK to continue` uniquement lorsque vous êtes prêt.
5. **Ne coupez jamais le courant, ne retirez pas la clé et ne manipulez pas l’ampli pendant l’écriture ou le redémarrage.** Attendez **UPGRADE SUCCESS** et le retour en FM, même si les dix minutes sont dépassées. Éteignez ensuite l’ampli, retirez la clé, rallumez-le et restaurez les réglages.

### Empreinte SHA-256 de la V3.5

```text
01ccf3dfc9cc1ad7b5ad48cbd75a9de2a94a67ee9326ae4cdb7f1af880a82001
```

Dans le dossier contenant les deux téléchargements, utilisez la commande adaptée à votre système. Sous Windows, comparez le résultat à l’empreinte ci-dessus.

| Système | Commande |
| --- | --- |
| macOS | `shasum -a 256 -c SHA256SUMS` |
| Linux | `sha256sum -c SHA256SUMS` |
| Windows PowerShell | `Get-FileHash .\AVR1710_USBV002_23.fw -Algorithm SHA256` |

## Reproduire le firmware

Cette étape facultative nécessite Python 3 et le fichier constructeur original de 6 291 456 octets. Vérifiez son SHA-256 avant de commencer.

```text
396f14e3aea394685647b5a366107fd7e4150283a2c42a04428c955ce3cdf34b
```

Depuis la racine du dépôt, choisissez un nouveau fichier de sortie.

```sh
python3 patch.py v3.5-nuit "/chemin/AVR1710_USBV002_23.fw" AVR1710-nuit.fw
```

Le script vérifie l’empreinte d’entrée, les octets à modifier et l’empreinte finale avant d’écrire. Les différences binaires figurent dans [patches.json](patches.json). Pour l’installation, la copie sur clé doit porter le nom `AVR1710_USBV002_23.fw`.

Les variantes historiques `arc` (correctif CEC seul) et `arc-airplay-dlna` (CEC et affichage de façade de la [première publication](https://github.com/SupraDolph/harman-kardon-avr171-firmware/releases/tag/v002.23-community.1)) restent disponibles. Elles ne comprennent ni la relance automatique ARC ni l’interface Nuit.

Projet indépendant de Harman Kardon. Une empreinte identique confirme l’intégrité du fichier. Elle ne garantit pas sa compatibilité matérielle.
