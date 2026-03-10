# AI Agent Instructions for new-game-ai

## Project Overview
This workspace is for developing AI systems tailored for games. The project aims to create intelligent agents capable of playing games, making strategic decisions, or enhancing player experiences through machine learning and game theory.

## Tech Stack
- **Primary Language**: Python (recommended for AI/ML flexibility)
- **AI/ML Frameworks**: TensorFlow, PyTorch, or scikit-learn for model development
- **Game Development**: Pygame for simple 2D games, or integration with Unity/Unreal for complex projects
- **Version Control**: Git with GitHub for collaboration
- **Environment**: Use virtual environments (venv or conda) to manage dependencies

## Principles
- **Modularity**: Break down AI components into reusable modules (e.g., decision trees, neural networks, pathfinding)
- **Testability**: Design code to be easily testable, especially for AI behaviors
- **Performance**: Optimize for real-time game environments where possible
- **Documentation**: Include clear docstrings, comments, and README updates for complex algorithms
- **Ethical AI**: Consider fairness, bias mitigation, and responsible AI practices in game contexts

## Anti-patterns
- **Over-engineering**: Avoid complex architectures for simple game mechanics
- **Ignoring game constraints**: Don't build AI that ignores real-time performance needs
- **Hardcoded parameters**: Use configuration files or environment variables instead
- **Lack of iteration**: Fail to test and refine AI models through gameplay feedback
- **Poor error handling**: AI should gracefully handle unexpected game states

## Development Workflow
1. **Setup**: Create a virtual environment and install initial dependencies (e.g., `pip install numpy matplotlib`)
2. **Prototyping**: Start with simple scripts to test AI concepts
3. **Integration**: Build towards integrating AI into game loops
4. **Testing**: Use unit tests for logic and simulation for AI performance
5. **Iteration**: Gather feedback from test games and refine models

## Coding Standards
- Follow PEP 8 style guide for Python
- Use type hints for function parameters and returns
- Name variables and functions descriptively (e.g., `calculate_best_move` instead of `calc`)
- Keep functions under 50 lines; break larger ones into helpers

## Build/Test Commands
- **Install dependencies**: `pip install -r requirements.txt`
- **Run tests**: `python -m pytest` (once pytest is added)
- **Train model**: Custom scripts (e.g., `python train_agent.py`)
- **Run game demo**: `python game_demo.py`

## Potential Pitfalls
- **Dependency conflicts**: Use requirements.txt to pin versions
- **Training time**: AI training can be computationally intensive; consider cloud resources
- **Game state complexity**: Simplify initial game representations to avoid overwhelming the AI
- **Randomness in games**: Ensure AI handles stochastic elements robustly

## Key Files/Directories
- `src/`: Source code for AI agents and game logic
- `models/`: Saved trained models
- `tests/`: Unit and integration tests
- `data/`: Training data or game assets
- `docs/`: Documentation for algorithms and usage

This is a starting point for the project. As development progresses, update these instructions to reflect actual conventions and architecture decisions.