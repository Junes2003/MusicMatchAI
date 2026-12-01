# MusicMatch AI – Problemformulering

## Problem og målgruppe
Det kan være svært at finde nye sange, der passer til ens musiksmag. Målgruppen er musiklyttere, der gerne vil opdage musik, som minder om deres yndlingssange.

## Formål
Vi vil udvikle et anbefalingssystem, der foreslår lignende sange ud fra musikalske egenskaber i et Spotify-datasæt.

## Valg af metode
Vi anvender Unsupervised Learning med K-Means Clustering, fordi datasættet ikke indeholder facit for, hvilke sange en bruger kan lide. K-Means grupperer sange med lignende egenskaber, såsom tempo, energi og dansevenlighed. Inden for sangens gruppe rangeres anbefalingerne efter lighed med den valgte sang ved hjælp af cosine similarity.

## Input og output
- Input: En sang, som brugeren vælger fra datasættet.
- Output: Op til fem lignende sange med titel og kunstner, uden at gentage den valgte sang.

## Afgrænsning og evaluering
Vi bruger et eksisterende datasæt og udvikler løsningen i Python i Google Colab. Vi behøver ikke Spotify-login eller en live API. Modellen evalueres med Silhouette Score og sammenligning af forskellige antal grupper. Anbefalingerne vurderes også med konkrete eksempler, da en god gruppering ikke nødvendigvis betyder, at brugeren kan lide sangene.
