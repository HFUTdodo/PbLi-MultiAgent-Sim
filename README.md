# Multi-Agent Fusion Material Simulator (Pb-Li Permeation)

## 📌 Project Overview
This repository demonstrates an LLM-driven **Multi-Agent System (MAS)** designed to automate the simulation, physical validation, and reporting of Deuterium permeation in liquid Pb-Li blankets for nuclear fusion reactors.

## 🚀 Core Architecture (Actor-Critic Framework)
This system mitigates "Physics Hallucinations" in LLMs by introducing a multi-agent separation of concerns:
1. **Engineer Agent (Actor)**: Formulates PDE constraints for isotope diffusion.
2. **Physics Critic Agent (Critic)**: Evaluates the generated output against fundamental thermodynamic laws (e.g., Sieverts' Law $C = K_s \sqrt{P}$) and mass conservation principles.
3. **Presenter Agent**: Automates the generation of native, vector-editable PowerPoint presentations via `python-pptx` (bypassing static bitmaps).

## 🛠️ Usage
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the MAS orchestrator
python main_orchestrator.py