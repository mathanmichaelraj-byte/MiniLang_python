import sys
from runtime.interpreter import run_file

def main():
    if len(sys.argv) < 3:
        print("Usage: python cli.py run file.mc")
        return

    command = sys.argv[1]
    file = sys.argv[2]

    if command == "run":
        run_file(file)

if __name__ == "__main__":
    main()