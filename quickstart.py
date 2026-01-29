"""Quick start script for the entire project."""

import os
import sys
import subprocess
from pathlib import Path


def run_command(cmd, cwd=None):
    """Run a shell command."""
    print(f"\n{'='*60}")
    print(f"Running: {cmd}")
    print(f"{'='*60}")
    result = subprocess.run(cmd, shell=True, cwd=cwd)
    return result.returncode == 0


def main():
    """Run the complete setup."""
    project_root = Path(__file__).parent
    
    print(f"""
    ╔══════════════════════════════════════════════════════╗
    ║     Tech Salary Predictor - Quick Start Setup        ║
    ╚══════════════════════════════════════════════════════╝
    """)
    
    # Step 1: Train ML Model
    print("\n[1/4] Training ML Model...")
    if not run_command("pip install -r requirements.txt && python src/train.py", 
                       cwd=project_root / "ml_model"):
        print("❌ ML model training failed")
        sys.exit(1)
    print("✓ ML model trained successfully")
    
    # Step 2: Setup Backend
    print("\n[2/4] Setting up Backend API...")
    if not run_command("pip install -r requirements.txt", 
                       cwd=project_root / "backend"):
        print("❌ Backend setup failed")
        sys.exit(1)
    print("✓ Backend dependencies installed")
    
    # Step 3: Setup Frontend
    print("\n[3/4] Setting up Frontend...")
    if not run_command("npm install", cwd=project_root / "frontend"):
        print("❌ Frontend setup failed")
        sys.exit(1)
    print("✓ Frontend dependencies installed")
    
    # Step 4: Info
    print("\n[4/4] Setup Complete!")
    print(f"""
    ╔══════════════════════════════════════════════════════╗
    ║          Setup Completed Successfully!               ║
    ╚══════════════════════════════════════════════════════╝
    
    📦 What's been setup:
    ✓ ML model trained and saved
    ✓ Backend API dependencies installed
    ✓ Frontend dependencies installed
    
    🚀 Next steps:
    
    1. Start Backend API:
       cd backend
       python main.py
       
    2. Start Frontend (new terminal):
       cd frontend
       npm run dev
       
    3. Access the application:
       Frontend: http://localhost:5173
       API: http://localhost:8000
       API Docs: http://localhost:8000/docs
    
    4. Run tests:
       cd backend
       pytest tests/ -v
    
    5. Deploy:
       - AWS: See deployment/aws_deploy.md
       - GCP: See deployment/gcp_deploy.md
       - Docker: docker-compose up
    
    📚 Documentation:
    - README.md (Project overview)
    - ml_model/README.md (ML component)
    - backend/README.md (API component)
    - frontend/README.md (UI component)
    - deployment/README.md (Deployment guides)
    
    ✨ Happy coding!
    """)


if __name__ == "__main__":
    main()
