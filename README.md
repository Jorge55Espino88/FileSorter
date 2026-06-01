# 📂 Advanced Recursive File Sorter & Cleaner

A high-performance Python automation script designed to recursively sweep, categorize, and deeply clean directories. Unlike standard flat file organizers, this utility traverses entire directory trees using a synchronized structure, isolates files by extension category, and performs post-mutilation garbage collection by wiping out orphaned empty folders.

---

## ⚡ Key Engineering Features

### 1. 🛡️ Real-Time Directory Tree Shield (`os.walk` Modification)
To avoid the notorious infinite loop crash where the script recursively enters the newly generated category folders it just built, the traveler logic modifies the `sub_dir` list **in-place** over each iteration:
sub_dir[:] = [d for d in sub_dir if d not in protected_folders]

This forces os.walk() to drop targeted destination paths dynamically from its scanning queue, preventing data duplication or FileNotFoundError exceptions.

2. 🗂️ Categorized Extension Mapping
Instead of flooding your filesystem with dozens of individual folder names per extension (which creates a second layer of clutter), the engine maps file extensions directly to predefined high-level buckets:

Images: .png, .jpg, .jpeg, .gif

Documents: .pdf, .docx, .xlsx, .txt, .csv

Compressed: .zip, .rar

Others: Any unregistered extension type fallback.

3. 🧹 Post-Sort Garbage Collection (Bottom-Up Purge)
Once files are safely moved to the root categories, the script executes a secondary inverted directory traversal (topdown=False). It evaluates directory weights and removes newly emptied sub-folders from the inside out using os.rmdir(), leaving a pristine, modern file hierarchy.

🏗️ Technical Architecture
The script relies completely on Python's native standard libraries for maximum portable execution speeds without external package bloat:
AdvancedFileSorter/
│
├── main.py            # Main automation engine (Traverser, Shield, and Purge logic)
└── README.md          # System architecture documentation

⚙️ How It Works Under the Hood
Path Verification: Validates user directory paths via standard input gates using os.path.exists().

Dynamic Tree Sweeping: Initiates a recursive root-to-base scan. If target categories do not exist, they are generated cleanly using os.makedirs().

Safe Relocation: Moves binary and text file structures through shutil.move(), executing file path validations beforehand to avoid moving files onto themselves.

Deep Structural Cleanup: Sweeps the directory branches backwards, identifying empty folder signatures (not os.listdir()) and purging them safely.

🚀 Execution & Usage
Open your terminal or shell interface.

Initialize the program:
python main.py
Provide the full absolute path of the directory you wish to clean when prompted:

Please provide a file path to sort: C:\Users\your_username\Downloads\ChaosFolder
Developed with 💻 and ☕. Keep your directories pristine, one recursive tree at a time!