---
description: >-
  Access folders named checkpoints in JupyterLab by renaming them, moving files
  through the interface, or using terminal commands.
---

# JupyterLab checkpoints folder access

If you’re unable to open a folder named “checkpoints” in JupyterLab, this is a known issue where JupyterLab treats “checkpoints” as a reserved keyword.

## The issue <a href="#the-issue" id="the-issue"></a>

JupyterLab cannot open any directory named exactly “checkpoints”. When you try to click on it, nothing happens because the system triggers its internal `listCheckpoints` function instead of opening the directory. This commonly affects ML model directories and ComfyUI installations.

## Solutions <a href="#solutions" id="solutions"></a>

### Option 1: Temporarily rename via terminal <a href="#option-1-temporarily-rename-via-terminal" id="option-1-temporarily-rename-via-terminal"></a>

Access the terminal in JupyterLab or through SSH and rename the folder:

{% code title="Rename to access" %}
```
# Rename to make it accessible
mv checkpoints checkpoint

# After working with the files, rename back
mv checkpoint checkpoints
```
{% endcode %}

The `mv` command only renames the folder, it doesn’t delete any data.

### Option 2: Drag and drop method <a href="#option-2-drag-and-drop-method" id="option-2-drag-and-drop-method"></a>

Download your files to a different directory, then use JupyterLab’s interface to drag and drop files into the checkpoints folder. The folder won’t open, but it will accept dropped files.

### Option 3: Use the terminal for file operations <a href="#option-3-use-the-terminal-for-file-operations" id="option-3-use-the-terminal-for-file-operations"></a>

Work with the checkpoints folder entirely through the terminal:

{% code title="Access checkpoints via terminal" %}
```
# List contents
ls -la checkpoints/

# Copy files in
cp /path/to/model.safetensors checkpoints/

# Move files in
mv ~/downloaded-model.ckpt checkpoints/
```
{% endcode %}

## Related information <a href="#related-information" id="related-information"></a>

This issue has been reported in multiple GitHub issues and affects both JupyterLab and classic Jupyter Notebook. The folder name “checkpoints” conflicts with Jupyter’s internal checkpoint system for notebook files.Last modified on September 1, 2026<a href="https://github.com/runpod/docs/edit/main/pods/troubleshooting/jupyterlab-checkpoints-folder.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/pods/troubleshooting/jupyterlab-checkpoints-folder" target="_blank">Raise issue</a>
