#!/bin/bash

################################################################################
#  SPORTS NEWS SCRAPER - AUTOMATED SETUP SCRIPT
#
#  This script automates the setup process for the Sports News Scraper.
#
#  Usage:
#    bash SETUP.sh              # Interactive setup
#    bash SETUP.sh backend      # Setup backend only
#    bash SETUP.sh frontend     # Setup frontend only
#    bash SETUP.sh both         # Setup both frontend and backend
#    bash SETUP.sh verify       # Verify all files exist
#    bash SETUP.sh clean        # Clean up and reset
#
################################################################################

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Script info
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON_VERSION_REQUIRED="3.9"
NODE_VERSION_REQUIRED="14"

################################################################################
# Utility Functions
################################################################################

print_header() {
    echo -e "\n${BLUE}═══════════════════════════════════════════════════════════${NC}"
    echo -e "${BLUE}  $1${NC}"
    echo -e "${BLUE}═══════════════════════════════════════════════════════════${NC}\n"
}

print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_info() {
    echo -e "${YELLOW}ⓘ $1${NC}"
}

check_command() {
    if command -v "$1" &> /dev/null; then
        print_success "$1 is installed"
        return 0
    else
        print_error "$1 is not installed"
        return 1
    fi
}

check_python() {
    if ! command -v python3 &> /dev/null; then
        print_error "Python 3 is not installed"
        echo "Download from: https://www.python.org/downloads/"
        return 1
    fi
    
    PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
    print_success "Python $PYTHON_VERSION is installed"
}

check_nodejs() {
    if ! command -v node &> /dev/null; then
        print_error "Node.js is not installed"
        echo "Download from: https://nodejs.org/"
        return 1
    fi
    
    NODE_VERSION=$(node --version)
    print_success "Node.js $NODE_VERSION is installed"
}

################################################################################
# Setup Functions
################################################################################

setup_backend() {
    print_header "Setting Up Backend"
    
    cd "$SCRIPT_DIR/backend" || exit 1
    
    print_info "Creating virtual environment..."
    python3 -m venv venv
    print_success "Virtual environment created"
    
    print_info "Activating virtual environment..."
    source venv/bin/activate
    print_success "Virtual environment activated"
    
    print_info "Installing Python dependencies..."
    pip install --upgrade pip
    pip install -r requirements.txt
    print_success "Python dependencies installed"
    
    print_info "Running database migrations..."
    python manage.py migrate
    print_success "Database migrations completed"
    
    print_success "Backend setup complete!"
    
    echo -e "\n${GREEN}Next steps:${NC}"
    echo "1. Activate venv: source backend/venv/bin/activate"
    echo "2. Run server: python manage.py runserver"
    echo "3. Visit: http://localhost:8000/api/sports/today/"
}

setup_frontend() {
    print_header "Setting Up Frontend"
    
    cd "$SCRIPT_DIR/frontend" || exit 1
    
    if [ ! -f "package.json" ]; then
        print_info "Creating React app structure..."
        npx create-react-app . --template minimal
        print_success "React app created"
    fi
    
    print_info "Installing npm dependencies..."
    npm install
    print_success "npm dependencies installed"
    
    print_success "Frontend setup complete!"
    
    echo -e "\n${GREEN}Next steps:${NC}"
    echo "1. cd frontend"
    echo "2. npm start"
    echo "3. Visit: http://localhost:3000"
}

setup_both() {
    print_header "Setting Up Sports News Scraper"
    
    echo -e "${YELLOW}This will setup both backend and frontend${NC}\n"
    
    # Check prerequisites
    print_header "Checking Prerequisites"
    
    check_python || exit 1
    check_nodejs || exit 1
    
    # Setup backend
    setup_backend
    
    # Setup frontend  
    setup_frontend
    
    print_header "Setup Complete!"
    
    echo -e "${GREEN}Your Sports News Scraper is ready to run!${NC}\n"
    echo "To start the application:"
    echo ""
    echo "Terminal 1 (Backend):"
    echo "  cd backend"
    echo "  source venv/bin/activate  # Windows: venv\\Scripts\\activate"
    echo "  python manage.py runserver"
    echo ""
    echo "Terminal 2 (Frontend):"
    echo "  cd frontend"
    echo "  npm start"
    echo ""
    echo "Then visit: http://localhost:3000"
}

verify_files() {
    print_header "Verifying Files"
    
    local missing_files=0
    
    # Backend files
    local backend_files=(
        "backend/manage.py"
        "backend/requirements.txt"
        "backend/django_project/settings.py"
        "backend/django_project/urls.py"
        "backend/sports/scraper.py"
        "backend/sports/views.py"
        "backend/sports/models.py"
        "backend/sports/serializers.py"
    )
    
    echo -e "\n${BLUE}Backend Files:${NC}"
    for file in "${backend_files[@]}"; do
        if [ -f "$SCRIPT_DIR/$file" ]; then
            print_success "$file"
        else
            print_error "$file - MISSING"
            ((missing_files++))
        fi
    done
    
    # Frontend files
    local frontend_files=(
        "frontend/App.jsx"
        "frontend/App.css"
        "frontend/package.json"
    )
    
    echo -e "\n${BLUE}Frontend Files:${NC}"
    for file in "${frontend_files[@]}"; do
        if [ -f "$SCRIPT_DIR/$file" ]; then
            print_success "$file"
        else
            print_error "$file - MISSING"
            ((missing_files++))
        fi
    done
    
    # Documentation files
    local doc_files=(
        "START_HERE.txt"
        "QUICKSTART.md"
        "README.md"
        "PROJECT_SUMMARY.md"
        "testing.md"
    )
    
    echo -e "\n${BLUE}Documentation Files:${NC}"
    for file in "${doc_files[@]}"; do
        if [ -f "$SCRIPT_DIR/$file" ]; then
            print_success "$file"
        else
            print_error "$file - MISSING"
            ((missing_files++))
        fi
    done
    
    if [ $missing_files -eq 0 ]; then
        print_success "All files present!"
    else
        print_error "$missing_files files are missing"
        return 1
    fi
}

clean_setup() {
    print_header "Cleaning Setup"
    
    echo -e "${YELLOW}This will remove:${NC}"
    echo "  - Backend virtual environment"
    echo "  - Backend database"
    echo "  - Backend logs"
    echo "  - Frontend node_modules"
    echo "  - Frontend build folder"
    echo ""
    read -p "Continue? (y/N) " -n 1 -r
    echo
    
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        print_info "Cancelled"
        return
    fi
    
    # Clean backend
    if [ -d "backend/venv" ]; then
        print_info "Removing backend virtual environment..."
        rm -rf backend/venv
        print_success "Removed"
    fi
    
    if [ -f "backend/db.sqlite3" ]; then
        print_info "Removing backend database..."
        rm backend/db.sqlite3
        print_success "Removed"
    fi
    
    if [ -d "backend/logs" ]; then
        print_info "Removing backend logs..."
        rm -rf backend/logs
        print_success "Removed"
    fi
    
    # Clean frontend
    if [ -d "frontend/node_modules" ]; then
        print_info "Removing frontend node_modules..."
        rm -rf frontend/node_modules
        print_success "Removed"
    fi
    
    if [ -d "frontend/build" ]; then
        print_info "Removing frontend build..."
        rm -rf frontend/build
        print_success "Removed"
    fi
    
    print_success "Cleanup complete!"
    echo "You can now run: bash SETUP.sh both"
}

show_help() {
    cat << EOF
${BLUE}Sports News Scraper - Automated Setup Script${NC}

${YELLOW}Usage:${NC}
  bash SETUP.sh [command]

${YELLOW}Commands:${NC}
  (none)      Interactive setup menu
  backend     Setup backend only
  frontend    Setup frontend only
  both        Setup both components
  verify      Verify all files exist
  clean       Clean and reset setup
  help        Show this help message

${YELLOW}Examples:${NC}
  bash SETUP.sh              # Interactive menu
  bash SETUP.sh both         # Setup everything
  bash SETUP.sh verify       # Check files
  bash SETUP.sh clean        # Clean setup

${YELLOW}For manual setup, see:${NC}
  - START_HERE.txt for quick overview
  - QUICKSTART.md for 5-minute guide
  - README.md for complete documentation

EOF
}

interactive_menu() {
    print_header "Sports News Scraper Setup"
    
    echo "Choose setup option:"
    echo ""
    echo "1) Setup Backend Only"
    echo "2) Setup Frontend Only"
    echo "3) Setup Both (Backend + Frontend)"
    echo "4) Verify Files"
    echo "5) Clean and Reset"
    echo "6) Exit"
    echo ""
    read -p "Enter choice (1-6): " choice
    
    case $choice in
        1)
            check_python || exit 1
            setup_backend
            ;;
        2)
            check_nodejs || exit 1
            setup_frontend
            ;;
        3)
            setup_both
            ;;
        4)
            verify_files
            ;;
        5)
            clean_setup
            ;;
        6)
            print_info "Exiting"
            exit 0
            ;;
        *)
            print_error "Invalid choice"
            exit 1
            ;;
    esac
}

################################################################################
# Main Entry Point
################################################################################

main() {
    case "$1" in
        backend)
            check_python || exit 1
            setup_backend
            ;;
        frontend)
            check_nodejs || exit 1
            setup_frontend
            ;;
        both)
            setup_both
            ;;
        verify)
            verify_files
            ;;
        clean)
            clean_setup
            ;;
        help|--help|-h)
            show_help
            ;;
        *)
            if [ -z "$1" ]; then
                interactive_menu
            else
                print_error "Unknown command: $1"
                echo "Use 'bash SETUP.sh help' for usage information"
                exit 1
            fi
            ;;
    esac
}

# Run main function
main "$@"
