#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Hash Visualizer
Auteur  : Rami Bahloul
Description : Un outil qui montre le hachage (MD5, SHA-1, SHA-256) d'une chaîne
              et l'effet avalanche lorsqu'on modifie légèrement l'entrée.
"""

import hashlib


def compute_hashes(text: str) -> dict:
    """Calcule les hashs MD5, SHA-1 et SHA-256 d'une chaîne."""
    return {
        "MD5": hashlib.md5(text.encode()).hexdigest(),
        "SHA-1": hashlib.sha1(text.encode()).hexdigest(),
        "SHA-256": hashlib.sha256(text.encode()).hexdigest(),
    }


def show_hashes(text: str):
    """Affiche joliment les hashs calculés."""
    hashes = compute_hashes(text)
    print(f"\n🔑 Chaîne saisie : {text}")
    for algo, value in hashes.items():
        print(f"{algo:<7}: {value}")


def avalanche_effect(original: str, modified: str):
    """Compare deux chaînes et montre l'effet avalanche sur les hashs."""
    print("\n=== Effet Avalanche ===")
    print(f"Original : {original}")
    print(f"Modifié  : {modified}\n")

    orig_hashes = compute_hashes(original)
    mod_hashes = compute_hashes(modified)

    for algo in orig_hashes:
        print(f"{algo}:")
        print(f"  {original:<8} → {orig_hashes[algo]}")
        print(f"  {modified:<8} → {mod_hashes[algo]}")
        print()


if __name__ == "__main__":
    print("=== Hash Visualizer ===")
    text = input("Entrez une chaîne : ").strip()
    show_hashes(text)

    choice = input("\nVoulez-vous tester l'effet avalanche ? (o/n) : ").lower()
    if choice == "o":
        modified = input("Entrez une version légèrement modifiée : ").strip()
        avalanche_effect(text, modified)

    print("Merci d'avoir utilisé Hash Visualizer !")