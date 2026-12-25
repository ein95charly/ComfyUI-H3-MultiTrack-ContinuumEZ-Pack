# 🎬 ComfyUI H3 MultiTrack Studio • Continuum-EZ + Spectrum (Community Pack)

**🇬🇧 English** | **🇫🇷 Français** *(UI & Workflow Notes natively support **EN | FR | 中文 | ES**)*

---

## 📦 Download & Security Scan / Téléchargement & Analyse Antivirus

* **📥 Direct Download (v1.0 Pack `.zip`)**: Go to the **[Releases](../../releases/latest)** section on the right and click **`H3_MultiTrack_ContinuumEZ_Community_Pack.zip`**.
* **🛡️ VirusTotal Scan (0 Detections — 100% Clean & Open-Source)**:  
  👉 https://www.virustotal.com/gui/file/34f401b467dbce25c4f57020b6eea3c9c10c04220efd8fa87a194bb1a7636784?nocache=1 
  *(Both `Install_Dependencies.bat` and `install_dependencies.py` are plain-text scripts that you can inspect directly in any text editor or right here on GitHub.)*

  ☕ Support the Project (Optional Donation / Soutenir le partage) :
If this workflow saves you time and you'd like to buy me a coffee / Si ce workflow vous aide et que vous souhaitez soutenir mon travail :
👉 PayPal : https://www.paypal.com/paypalme/ein95charly ❤️

---

## 🇬🇧 English Overview

A clean, lightweight, production-ready **MiniMax H3** filmmaking workflow for **ComfyUI** — combining a full **MultiTrack NLE Timeline**, **H3 Continuum-EZ** seamless scene continuity, **Film Bible** identity/voice locking, and **Spectrum H3** acceleration.

### ✨ Key Features
* **🎞️ MultiTrack Studio NLE**: Shot track, audio/video reference tracks, subtitle track, multi-take A/B split comparison, and 1-click single-shot re-rolling (`▶ Shot #N`).
* **🔗 H3 Continuum-EZ Continuity (`22f` / `39f`)**: Powered by [ComfyUI-H3-Continuum-EZ](https://github.com/ukr8b3g-cmyk/ComfyUI-H3-Continuum-EZ) (`reference_context_v1` + 4-stage Seam Guard) for seamless shot-to-shot video & audio continuation.
* **📖 Film Bible & Cross-Scene Voice Prints**: Register characters, sets, and 15s voice prints once (`@Hero`, `@Voice_Hero`) for consistent faces and voices across your entire film.
* **⚡ Spectrum MiniMax H3 + 3 LoRA Slots + Latent Upscaler**: ~30% faster sampling out of the box, 3 optional community LoRA slots (`Ctrl+B`), and native 3D-Conv Latent Upscaler support (`Dual` / `SelfLift`).
* **🌐 Live 4-Language Switcher**: Switch the entire UI and canvas notes live between **English, Français, 中文, and Español**.

### 🛠️ 1-Click Installation
1. Download and unzip **`H3_MultiTrack_ContinuumEZ_Community_Pack.zip`** from **[Releases](../../releases/latest)**.
2. Run **`Install_Dependencies.bat`** (Windows) or `python install_dependencies.py` (Linux/macOS).
3. Select your **`ComfyUI/custom_nodes`** folder when prompted — the script automatically installs:
   * `ComfyUI-H3-MultiTrack-ContinuumEZ` (included, with Continuum-EZ engine)
   * [ComfyUI-Spectrum-MiniMax-H3](https://github.com/xmarre/ComfyUI-Spectrum-MiniMax-H3)
   * [ComfyUI-KJNodes](https://github.com/kijai/ComfyUI-KJNodes)
   * [ComfyUI-H3-CrispVAE](https://github.com/dheeai/ComfyUI-H3-CrispVAE)
   * Required Python packages + copies the workflow into `ComfyUI/user/default/workflows/`.
4. Restart ComfyUI (`F5`) and open **`MultiTrack_ContinuumEZ_3LoRA_Spectrum_Community.json`**!
5. Open **`Guide_MultiTrack_ContinuumEZ_4Langs.html`** (or read the workflow Note) for base model Hugging Face links — feel free to use any MiniMax H3 model/quantization you prefer!
6. To update my future releases : Since you already installed v1.0 and have all the dependencies ready, updating to v1.1 takes just 5 seconds (don't grab only the `.json`, as the engine fixes + new pitch-black Studio UI live inside the `ComfyUI-H3-MultiTrack-ContinuumEZ` node folder):

- **Option A (Manual — 5 sec):** Download the new v1.1 ZIP, overwrite `ComfyUI/custom_nodes/ComfyUI-H3-MultiTrack-ContinuumEZ` with the new folder, and load the updated `MultiTrack_ContinuumEZ_3LoRA_Spectrum_Community.json`.
- **Option B (1-Click):** Or simply run `Install_Dependencies.bat` again — since your other dependencies are already installed, it will skip them and only update `ComfyUI-H3-MultiTrack-ContinuumEZ` + the workflow automatically.

Then just restart ComfyUI and press `Ctrl + F5` in your browser to load the new black Timeline & Project Combine UI!

---

## 🇫🇷 Présentation en Français

Un workflow **MiniMax H3** moderne, propre et léger pour **ComfyUI**, pensé pour réaliser de vrais courts-métrages cohérents sans nœuds superflus : **Timeline MultiTrack**, continuité **H3 Continuum-EZ**, **Bible du Film** (visages + voix) et accélération **Spectrum H3**.

### 🛠️ Installation en 1 clic
1. Téléchargez et décompressez **`H3_MultiTrack_ContinuumEZ_Community_Pack.zip`** depuis l'onglet **[Releases](../../releases/latest)** à droite.
2. Double-cliquez sur **`Install_Dependencies.bat`** (Windows) ou lancez `python install_dependencies.py`.
3. Ciblez simplement votre dossier **`ComfyUI/custom_nodes`** dans la fenêtre qui s'ouvre : tous les custom nodes requis, les dépendances Python et le workflow s'installent automatiquement.
4. Redémarrez ComfyUI (`F5`) et ouvrez **`MultiTrack_ContinuumEZ_3LoRA_Spectrum_Community.json`**.
5. Consultez la note intégrée au workflow ou ouvrez **`Guide_MultiTrack_ContinuumEZ_4Langs.html`** pour le guide complet illustré et les liens Hugging Face des modèles de base (vous êtes libre d'utiliser les modèles/quantifications MiniMax H3 de votre choix).
6. Pour les prochaines versions : Comme vous avez déjà installé la v1.0 et que toutes les dépendances sont prêtes, la mise à jour vers la v1.1 ne prend que 5 secondes (ne récupérez pas uniquement le fichier .json, car les correctifs du moteur ainsi que la nouvelle interface Studio noir profond se trouvent dans le dossier du nœud ComfyUI-H3-MultiTrack-ContinuumEZ) :

Option A (Manuelle — 5 s) : Téléchargez la nouvelle archive ZIP v1.1, remplacez le dossier ComfyUI/custom_nodes/ComfyUI-H3-MultiTrack-ContinuumEZ par le nouveau, puis chargez le workflow mis à jour MultiTrack_ContinuumEZ_3LoRA_Spectrum_Community.json.

Option B (En 1 clic) : Ou relancez simplement Install_Dependencies.bat — comme vos autres dépendances sont déjà installées, il les ignorera et mettra uniquement à jour ComfyUI-H3-MultiTrack-ContinuumEZ et le workflow automatiquement.

Ensuite, redémarrez simplement ComfyUI et appuyez sur Ctrl + F5 dans votre navigateur pour charger la nouvelle interface noire de la Timeline et de Project Combine !

---

### 🙏 Credits
* Continuity Engine: [ComfyUI-H3-Continuum-EZ](https://github.com/ukr8b3g-cmyk/ComfyUI-H3-Continuum-EZ)
* Spectral Acceleration: [ComfyUI-Spectrum-MiniMax-H3](https://github.com/xmarre/ComfyUI-Spectrum-MiniMax-H3)
* Base Timeline Architecture: [ComfyUI-Easy-Media](https://github.com/yolain/ComfyUI-Easy-Media)
* Utilities & VAE: [ComfyUI-KJNodes](https://github.com/kijai/ComfyUI-KJNodes) • [ComfyUI-H3-CrispVAE](https://github.com/dheeai/ComfyUI-H3-CrispVAE)
