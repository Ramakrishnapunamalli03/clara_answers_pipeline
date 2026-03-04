import os
import argparse
import subprocess
import glob

def main():
    parser = argparse.ArgumentParser(description="Batch process transcripts")
    parser.add_argument("--demo-dir", default="inputs", help="Dir with demo_*.txt files")
    parser.add_argument("--onboarding-dir", default="inputs", help="Dir with onboarding_*.txt files")
    args = parser.parse_args()

    demo_files = glob.glob(os.path.join(args.demo_dir, "demo_*.txt"))
    onboarding_files = glob.glob(os.path.join(args.onboarding_dir, "onboarding_*.txt"))

    print(f"Found {len(demo_files)} demo files and {len(onboarding_files)} onboarding files.")

    # Process all demo files first (Pipeline A)
    for f in demo_files:
        filename = os.path.basename(f)
        try:
            # demo_accountname.txt
            account_id = filename.split("_")[1].split(".")[0]
            print(f"--- Running Demo Pipeline for {account_id} ---")
            subprocess.run(["python", "scripts/pipeline.py", "--mode", "demo", "--id", account_id, "--input", f], check=True)
        except Exception as e:
            print(f"Error processing {filename}: {e}")

    # Process onboarding files (Pipeline B)
    for f in onboarding_files:
        filename = os.path.basename(f)
        try:
            # onboarding_accountname.txt
            account_id = filename.split("_")[1].split(".")[0]
            print(f"--- Running Onboarding Pipeline for {account_id} ---")
            subprocess.run(["python", "scripts/pipeline.py", "--mode", "onboarding", "--id", account_id, "--input", f], check=True)
        except Exception as e:
            print(f"Error processing {filename}: {e}")

    print("Batch processing complete.")

if __name__ == "__main__":
    main()
