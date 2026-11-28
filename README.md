# 🎅 Christmas Hats (Fabric, Minecraft 26.1.2, Java 25)

Trzy świąteczne czapki **w 3D** noszone w slocie hełmu:
`christmashats:santa_hat` (Mikołaj), `christmashats:elf_hat` (Elf), `christmashats:frost_hat` (Mroźna).

* nie dają ochrony (brak atrybutów i wytrzymałości), to czysta ozdoba
* pasują na każdego skina – to model itemu na głowie, a nie tekstura skina
* kliknij PPM z czapką w ręce, żeby ją założyć, albo wsadź ją w slot hełmu
* receptury: 3 wełny koloru czapki w środkowym rzędzie + 1 u góry + 3 futerka na dole
  (Mikołaj: czerwona + biała, Elf: zielona + czerwona, Mroźna: jasnoniebieska + biała)
* `/give @s christmashats:santa_hat`, są też w kreatywnym w zakładce *Narzędzia i przedmioty*

**Mod musi być na serwerze i u graczy** (dodaje nowe przedmioty).

## Budowanie
GitHub Actions (`.github/workflows/build.yml`) – push → jar w *Actions → Artifacts*, tag `v1.0.0` → *Releases*.
Lokalnie: JDK 25 + Gradle 9.x → `gradle build`.

## Regulacja wyglądu
Wszystko generuje `python3 tools/generate_hats.py` (kształt, kolory, receptury, nazwy).
Gdyby czapka była za duża/mała na głowie, zmień `scale` w `display.head` (domyślnie 1.6) i uruchom skrypt ponownie.
