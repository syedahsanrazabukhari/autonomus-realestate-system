#!/usr/bin/env python3
"""
LuxeHomes Agent System - Comprehensive Verification Script

This script verifies that all components of the agent system are properly
installed, configured, and working correctly.

Run this before deploying to production.
"""

import sys
import os
from typing import List, Tuple

# Color codes for terminal output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'

def print_header(text: str):
    print(f"\n{BLUE}{'='*60}{RESET}")
    print(f"{BLUE}{text.center(60)}{RESET}")
    print(f"{BLUE}{'='*60}{RESET}\n")

def print_success(text: str):
    print(f"{GREEN}✅ {text}{RESET}")

def print_error(text: str):
    print(f"{RED}❌ {text}{RESET}")

def print_warning(text: str):
    print(f"{YELLOW}⚠️  {text}{RESET}")

def print_info(text: str):
    print(f"{BLUE}ℹ️  {text}{RESET}")

def check_imports() -> List[Tuple[str, bool, str]]:
    """Check if all required modules can be imported"""
    results = []

    checks = [
        ("FastAPI", "fastapi", "Web framework"),
        ("SQLAlchemy", "sqlalchemy", "Database ORM"),
        ("Alembic", "alembic", "Database migrations"),
        ("Pydantic", "pydantic", "Data validation"),
        ("OpenAI Agents SDK", "agents", "Agent framework"),
        ("AsyncPG", "asyncpg", "PostgreSQL driver"),
        ("Uvicorn", "uvicorn", "ASGI server"),
    ]

    for name, module, description in checks:
        try:
            __import__(module)
            results.append((f"{name} ({description})", True, ""))
        except ImportError as e:
            results.append((f"{name} ({description})", False, str(e)))

    return results

def check_agent_components() -> List[Tuple[str, bool, str]]:
    """Check if all agent components can be imported"""
    results = []

    # Suppress SDK warnings
    import warnings
    warnings.filterwarnings('ignore', message='Tool name.*contains invalid characters')

    checks = [
        ("UserContext", "agent_definitions.context", "UserContext"),
        ("Triage Agent", "agent_definitions.triage_agent", "triage_agent"),
        ("Aria Agent", "agent_definitions.aria_agent", "aria_agent"),
        ("Booking Agent", "agent_definitions.booking_agent", "booking_agent"),
        ("Legal Agent", "agent_definitions.legal_agent", "legal_agent"),
        ("FAQ Agent", "agent_definitions.faq_agent", "faq_agent"),
        ("Relevance Guardrail", "guardrails.relevance_guard", "real_estate_guardrail"),
        ("save_lead tool", "tools.save_lead", "save_lead"),
        ("search_properties tool", "tools.search_properties", "search_properties"),
        ("get_property_detail tool", "tools.get_property_detail", "get_property_detail"),
        ("schedule_viewing tool", "tools.schedule_viewing", "schedule_viewing"),
    ]

    for name, module_path, attr_name in checks:
        try:
            module = __import__(module_path, fromlist=[attr_name])
            getattr(module, attr_name)
            results.append((name, True, ""))
        except Exception as e:
            results.append((name, False, str(e)))

    return results

def check_database_models() -> List[Tuple[str, bool, str]]:
    """Check if all database models can be imported"""
    results = []

    checks = [
        ("Lead Model", "models.lead", "Lead"),
        ("Property Model", "models.property", "Property"),
        ("Appointment Model", "models.appointment", "Appointment"),
        ("AdminUser Model", "models.admin_user", "AdminUser"),
        ("ChatSession Model", "models.chat_session", "ChatSession"),
    ]

    for name, module_path, attr_name in checks:
        try:
            module = __import__(module_path, fromlist=[attr_name])
            getattr(module, attr_name)
            results.append((name, True, ""))
        except Exception as e:
            results.append((name, False, str(e)))

    return results

def check_routers() -> List[Tuple[str, bool, str]]:
    """Check if all routers can be imported"""
    results = []

    checks = [
        ("Chat Router", "routers.chat", "router"),
        ("Properties Router", "routers.properties", "router"),
        ("Leads Router", "routers.leads", "router"),
        ("Admin Router", "routers.admin", "router"),
        ("Auth Router", "routers.auth", "router"),
    ]

    # Suppress SDK warnings
    import warnings
    warnings.filterwarnings('ignore', message='Tool name.*contains invalid characters')

    for name, module_path, attr_name in checks:
        try:
            module = __import__(module_path, fromlist=[attr_name])
            getattr(module, attr_name)
            results.append((name, True, ""))
        except Exception as e:
            results.append((name, False, str(e)))

    return results

def check_environment() -> List[Tuple[str, bool, str]]:
    """Check if required environment variables are set"""
    results = []

    required_vars = [
        ("DATABASE_URL", "PostgreSQL connection string"),
        ("OPENAI_API_KEY", "OpenAI API key for agents"),
        ("SECRET_KEY", "JWT secret key"),
    ]

    optional_vars = [
        ("TWILIO_ACCOUNT_SID", "Twilio for WhatsApp notifications"),
        ("TWILIO_AUTH_TOKEN", "Twilio auth token"),
        ("RESEND_API_KEY", "Resend for email notifications"),
    ]

    for var, description in required_vars:
        value = os.getenv(var)
        if value:
            # Mask sensitive values
            masked = value[:8] + "..." if len(value) > 8 else "***"
            results.append((f"{var} ({description})", True, f"Set: {masked}"))
        else:
            results.append((f"{var} ({description})", False, "Not set"))

    for var, description in optional_vars:
        value = os.getenv(var)
        if value:
            masked = value[:8] + "..." if len(value) > 8 else "***"
            results.append((f"{var} ({description}) [OPTIONAL]", True, f"Set: {masked}"))
        else:
            results.append((f"{var} ({description}) [OPTIONAL]", True, "Not set (optional)"))

    return results

def check_main_app() -> Tuple[bool, str]:
    """Check if the main FastAPI app can be imported"""
    try:
        import warnings
        warnings.filterwarnings('ignore', message='Tool name.*contains invalid characters')

        from main import app
        return True, f"FastAPI app loaded successfully"
    except Exception as e:
        return False, str(e)

def check_file_structure() -> List[Tuple[str, bool, str]]:
    """Check if all required files and directories exist"""
    results = []

    paths = [
        ("agent_definitions/", True),
        ("agent_definitions/__init__.py", False),
        ("agent_definitions/context.py", False),
        ("agent_definitions/triage_agent.py", False),
        ("agent_definitions/aria_agent.py", False),
        ("agent_definitions/booking_agent.py", False),
        ("agent_definitions/legal_agent.py", False),
        ("agent_definitions/faq_agent.py", False),
        ("guardrails/", True),
        ("guardrails/relevance_guard.py", False),
        ("tools/", True),
        ("tools/save_lead.py", False),
        ("tools/search_properties.py", False),
        ("tools/get_property_detail.py", False),
        ("tools/schedule_viewing.py", False),
        ("models/", True),
        ("models/chat_session.py", False),
        ("routers/", True),
        ("routers/chat.py", False),
        ("alembic/", True),
        ("alembic/versions/", True),
        ("main.py", False),
        ("config.py", False),
        ("database.py", False),
        (".env.example", False),
        ("AGENTS.md", False),
        ("QUICKSTART.md", False),
        ("IMPLEMENTATION_SUMMARY.md", False),
    ]

    for path, is_dir in paths:
        if is_dir:
            exists = os.path.isdir(path)
            results.append((f"Directory: {path}", exists, ""))
        else:
            exists = os.path.isfile(path)
            results.append((f"File: {path}", exists, ""))

    return results

def main():
    print_header("LuxeHomes Agent System Verification")

    all_passed = True

    # Check 1: File Structure
    print_header("1. File Structure")
    results = check_file_structure()
    for name, passed, msg in results:
        if passed:
            print_success(name)
        else:
            print_error(f"{name} - {msg}")
            all_passed = False

    # Check 2: Python Dependencies
    print_header("2. Python Dependencies")
    results = check_imports()
    for name, passed, msg in results:
        if passed:
            print_success(name)
        else:
            print_error(f"{name} - {msg}")
            all_passed = False

    # Check 3: Environment Variables
    print_header("3. Environment Variables")

    # Try to load .env file
    try:
        from dotenv import load_dotenv
        load_dotenv()
        print_info("Loaded .env file")
    except:
        print_warning(".env file not found or python-dotenv not installed")

    results = check_environment()
    for name, passed, msg in results:
        if passed:
            if "[OPTIONAL]" in name:
                print_info(f"{name} - {msg}")
            else:
                print_success(f"{name} - {msg}")
        else:
            print_error(f"{name} - {msg}")
            if "[OPTIONAL]" not in name:
                all_passed = False

    # Check 4: Database Models
    print_header("4. Database Models")
    results = check_database_models()
    for name, passed, msg in results:
        if passed:
            print_success(name)
        else:
            print_error(f"{name} - {msg}")
            all_passed = False

    # Check 5: Agent Components
    print_header("5. Agent Components")
    results = check_agent_components()
    for name, passed, msg in results:
        if passed:
            print_success(name)
        else:
            print_error(f"{name} - {msg}")
            all_passed = False

    # Check 6: API Routers
    print_header("6. API Routers")
    results = check_routers()
    for name, passed, msg in results:
        if passed:
            print_success(name)
        else:
            print_error(f"{name} - {msg}")
            all_passed = False

    # Check 7: Main Application
    print_header("7. Main Application")
    passed, msg = check_main_app()
    if passed:
        print_success(msg)
    else:
        print_error(f"Failed to load main app - {msg}")
        all_passed = False

    # Final Summary
    print_header("Verification Summary")

    if all_passed:
        print_success("All checks passed! ✨")
        print_info("\nNext steps:")
        print_info("1. Start the server: uvicorn main:app --reload")
        print_info("2. Test the API: python test_chat_integration.py")
        print_info("3. Check the docs: http://localhost:8000/docs")
        return 0
    else:
        print_error("Some checks failed. Please fix the issues above.")
        print_info("\nCommon fixes:")
        print_info("1. Install dependencies: pip install -r requirements-core.txt")
        print_info("2. Copy .env.example to .env and configure")
        print_info("3. Run migrations: alembic upgrade head")
        return 1

if __name__ == "__main__":
    sys.exit(main())
