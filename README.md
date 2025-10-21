# MINISEC  

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License: MIT](https://img.shields.io/badge/License-MIT-green)
![Build Status](https://img.shields.io/badge/Status-Active-brightgreen)

Outil Python éducatif pour **gérer et générer des mots de passe sécurisés**.  
Permet de stocker des identifiants localement dans un fichier chiffré et de générer des mots de passe aléatoires robustes.  
Aucun serveur, aucune base de données externe, 100 % local.

---

## Table des matières
- [Installation](#installation)
- [Usage](#usage)
- [Fonctionnalités](#fonctionnalités)
- [Contribuer](#contribuer)
- [Licence](#licence)

---

## Installation

Clone le dépôt :
```bash
git clone https://github.com/BlueT0m/minisec.git
cd minisec
```

Installe les dépendances :
```bash
pip install cryptography
```

---

## Usage

Lance le programme :
```bash
python main.py
```

L’application permet de :

- Ajouter un identifiant et un mot de passe pour un site ou un service.

- Consulter les mots de passe stockés.

- Générer un mot de passe sécurisé.

---

## Fonctionnalités

- Génération de mots de passe robustes (lettres, chiffres, symboles).

- Stockage local chiffré (AES via `cryptography`).

- Accès sécurisé par mot de passe maître.

- Export et import du coffre.

- Interface en ligne de commande simple.

- Code clair et pédagogique.

---

## Contribuer

1. Fork le dépôt.

2. Crée une nouvelle branche :
```bash
git checkout -b feature-name
```

3. Apporte tes modifications.

4. Pousse ta branche :
```bash 
git push origin feature-name
```

5. Ouvre une pull request.

---

## Licence

Ce projet est sous licence [MIT License](LICENSE).
