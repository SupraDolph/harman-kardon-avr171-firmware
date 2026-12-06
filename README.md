# Harman Kardon AVR-171 · correctifs V002.23

Correctifs communautaires expérimentaux pour un AVR-171 fonctionnant avec la mise à jour USB AVR-1710 V002.23. Le dépôt fournit les différences binaires et un outil Python 3 pour les appliquer à une copie de la mise à jour d’origine.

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
