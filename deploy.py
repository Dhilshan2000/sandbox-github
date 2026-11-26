import os
import sys

def main():
    target_host = os.getenv("DEPLOY_HOST", "dummy-target-vm.internal")
    fail_deliberately = os.getenv("FAIL_DEPLOY", "false").lower() == "true"

    print(f"Deploying application to host: {target_host}...")
    
    if fail_deliberately:
        print("ERROR: Connection to target host timed out (No space left on device on /opt/app).", file=sys.stderr)
        sys.exit(1)

    print(f"Successfully deployed release candidate to {target_host}!")
    sys.exit(0)

if __name__ == "__main__":
    main()
