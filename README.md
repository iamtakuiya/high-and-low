# Move multiple files
`find <directory>/ -name "*name.png" -exec mv {} <directory>/ \;`


Here's an explanation of each part of the code:

```bash
mkdir -p heart
```

- **Purpose:** Creates a directory named `heart` if it doesn't already exist.
- **Details:** The `-p` option ensures that no error is raised if the directory already exists, and it creates any necessary parent directories (not needed here, but good practice).

```bash
find cards/ -name "*Hearts.png" -exec mv {} heart/ \;
```

- **Purpose:** Finds all files within the `cards/` directory (and its subdirectories) that match the pattern `*Hearts.png`, then moves each of these files into the `heart/` directory.

Breaking it down:

- `find cards/`: Starts searching from the `cards/` directory.
- `-name "*Hearts.png"`: Filters files to only those whose filenames end with `Hearts.png`.
- `-exec mv {} heart/ \;`: For each file found (`{}` is a placeholder for the filename), executes the command `mv {}` `heart/`, which moves the file into the `heart/` directory.
- The `\;` indicates the end of the `-exec` command.

In summary, this code creates a destination directory and moves all matching `Hearts` card images into it, efficiently handling multiple files without relying on shell globbing.

Would you like me to help with anything else?