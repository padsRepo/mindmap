*__version__*  

0.0.2  

*__author__*  

Joe Corso  

*__date__*  

2025-02-05  

*__updated__*  

2026-07-23  

*__copyright__*  

Copyright 2025 Joe Corso  

*__license__*  

MIT License  

*__email__*  

pads.email.address@gmail.com  

*__status__*  

Production  

*__description__*  

A note taking app.  

\pagebreak
## mindmap

Mindmap is a small note taking app that can be used from either the command line, or within an app. It can also be integrated within an LLM, or a conky panel. The default save location of the notes is at: ~/docs/notes/note

### Mindmap
Mindmap is the main module used to create, write, read, or delete a note.

| Args | Description |
|-|-|
    notebook (str) |  The notebook you want to use. Default is `note`
    base_dir (str) |  Directory for your notes. Default is `~/docs/notes/`

#### __init__
Initialize the object

#### __str__
None

#### __repr__
None

#### menu
Start from the menu

#### newNote
Create a new note in your notebook

#### readNote
Read notes from your notebook

#### deleteNote
Delete a note from your notebook

#### newNotebook
Create a new notebook

### cli
Manage your notes from the CLI

