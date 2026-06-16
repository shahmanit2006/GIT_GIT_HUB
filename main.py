# Lesson 06: Git & GitHub for AI Engineers

# Git is a version control system that tracks changes in code over time.
# It allows developers to save different versions of a project and restore older versions if needed.
# GitHub is an online platform that hosts Git repositories and enables collaboration.
# AI engineers use Git to track experiments, manage model configurations, and collaborate on projects.
# Git helps maintain a complete history of a project and supports safe deployment of code.
# A Git repository is a directory that contains project files along with a hidden .git folder that stores version history, commits, branches, and configuration information.


# What is Git?
# Git is a distributed version control system. Every developer has a full copy of the repository history locally, making operations fast and enabling offline work.

# Clone an existing remote repository

# git clone is used when repository already exist on github and want to download it on computer.
# here we are not doing this because we didn't created repository yet on github.

# git clone https://github.com/user/ai-project.git
# git clone git@github.com:user/ai-project.git  # SSH (preferred)
# git clone url

# Check the status of your working directory
# git status 
# o/p ->Untracked files: main.py
# Meaning Git sees the file but isn't tracking it yet.

# Stage specific files
# git add <my_file_names>(here main.py)