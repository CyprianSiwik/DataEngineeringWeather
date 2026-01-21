import subprocess

def run_step(script):
    print(f"\nRunning {script}...")
    subprocess.run(["python", script], check=True)

if __name__ == "__main__":
    run_step("fetch_data.py")
    run_step("clean_data.py")
    run_step("train_model.py")

    print("\nPipeline completed successfully.")
