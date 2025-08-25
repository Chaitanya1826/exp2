# Experiment-2 (Waterfall Model) - Quadratic Solver

This folder contains multiple iterations (phases) of a quadratic equation solver following the Waterfall Model described in your PDF.

## Files included
- phase1_simple.py       : Basic solver (real roots only)
- phase2_linear_invalid.py : Adds linear-equation & invalid input handling
- phase3_complex.py      : Adds complex-root support using cmath
- final_quadratic.py     : Final polished version with formatting (use this by default)
- interactive_input.py   : Keyboard input version (imports final_quadratic)
- file_input_single.py   : Reads one set from input.txt and solves it
- file_input_multiple.py : Reads multiple sets from input_multi.txt and solves each
- input.txt              : Example single-set input file
- input_multi.txt        : Example multiple sets input file

## Step-by-step procedure (Windows + Git Bash)

1. Open Git Bash and go to your lab folder:
   ```bash
   cd "C:/Users/your_windows_user/OneDrive/Desktop/SE lab"
   ```

2. (If you want a fresh copy) Remove any previous Experiment-2 and create a new folder:
   ```bash
   rm -rf "Experiment-2"
   mkdir "Experiment-2"
   cd "Experiment-2"
   ```
   OR to keep the existing folder and use this package, copy the downloaded files into your existing folder.

3. Extract the provided ZIP into the Experiment-2 folder (or clone your repo and copy files).

4. Initialize a git repository (if you haven't already):
   ```bash
   git init
   git add .
   git commit -m "Add Experiment-2 phased quadratic solvers"
   ```

5. Create a repository on GitHub (name it `exp2`) and connect the remote:
   - If **no remote exists**:
     ```bash
     git remote add origin https://github.com/your_username/exp2.git
     ```
   - If a remote named `origin` already exists (you saw "error: remote origin already exists"), update it instead of re-adding:
     ```bash
     git remote set-url origin https://github.com/your_username/exp2.git
     ```
     Or remove and re-add:
     ```bash
     git remote remove origin
     git remote add origin https://github.com/your_username/exp2.git
     ```

6. Push to GitHub (first push set upstream branch):
   ```bash
   git branch -M main
   git push -u origin main
   ```

7. Run the programs locally (examples):
   ```bash
   python final_quadratic.py
   python interactive_input.py
   python file_input_single.py
   python file_input_multiple.py
   ```
   - For file_input_* scripts, edit `input.txt` / `input_multi.txt` with your own coefficients (a b c per line).

## Troubleshooting common errors in Git Bash (Windows)
- **mkdir: cannot create directory 'Experiment-2': File exists**
  - The directory already exists. Use `cd Experiment-2` instead or remove it first with `rm -rf Experiment-2`.
- **fatal: remote origin already exists** or `error: remote origin already exists.`
  - Use `git remote -v` to inspect remotes. Use `git remote remove origin` then add correct URL, or `git remote set-url origin <url>` to update.
- **Broken remote due to line breaks**
  - Ensure the URL is on a single line:
    ```bash
    git remote add origin https://github.com/YourUser/exp2.git
    ```

## Notes
- Use `python` on Windows if your `python` command points to the right interpreter. If not, use `python3` or the full path to python.exe.
- All scripts are pure Python and should work with Python 3.7+.
