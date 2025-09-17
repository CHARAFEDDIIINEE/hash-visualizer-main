# 🔐 Hash Visualizer

## 📌 Description
**Hash Visualizer** est un projet en Python qui illustre le fonctionnement des fonctions de hachage les plus utilisées en cybersécurité.  
Il permet de visualiser comment une simple chaîne de texte est transformée en empreinte unique et irréversible grâce à différents algorithmes :  

- **MD5**
- **SHA-1**
- **SHA-256**

Ce projet a aussi pour but de démontrer l’**effet avalanche**, c’est-à-dire qu’une petite modification dans la chaîne d’entrée (par exemple changer une lettre) entraîne un changement radical dans le hash obtenu.

---

## 🎯 Objectifs pédagogiques
- Comprendre le rôle des **fonctions de hachage** en cryptographie.  
- Manipuler les bibliothèques Python (`hashlib`).  
- Observer l’effet avalanche de manière concrète.  
- Fournir un outil simple pour tester rapidement plusieurs algorithmes de hachage.

---

## 🛠️ Fonctionnalités
- Entrée manuelle d’une chaîne → affichage du hash MD5, SHA-1 et SHA-256.  
- Option de comparer deux chaînes différentes pour observer l’effet avalanche.  
- Possibilité de charger un fichier (`test.txt`) contenant plusieurs chaînes à hacher automatiquement.  

---

## 🚀 Installation & Utilisation
### 1. Cloner le dépôt
```bash
git clone https://github.com/username/hash-visualizer.git
cd hash-visualizer
```
### 2. Exemple d’exécution
Entrez une chaîne : hello

MD5    : 5d41402abc4b2a76b9719d911017c592
SHA-1  : aaf4c61ddcc5e8a2dabede0f3b482cd9aea9434d
SHA-256: 2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824
