'''
Mindmap is a small note taking app that can be used from either the command line, or within an app. It can also be integrated within an LLM, or a conky panel. The default save location of the notes is at: ~/docs/notes/note

Modules:
  cli: Contains source code for CLI interface.

Classes:
  Mindmap: Base class for CRUD interface

Functions:
  menu: Generate a menu for a script or terminal
  newNote: Write a new note to `notebook`. Default: `note`
  readNote: Read notes from `notebook`
  deleteNote: Delete a note from a notebook
  newNotebook: Create a new notebook
'''

# metadata
__version__ = '0.0.5'
__author__ = 'Joe Corso'
__date__ = '2025-02-05'
__updated__ = '2026-08-07'
__copyright__ = 'Copyright 2025 Joe Corso'
__license__ = 'MIT License'
__email__ = 'pads.email.address@gmail.com'
__status__ = 'Production'
__description__ = "A note taking app."
#__all__ = ['Mindmap', 'cli']

import os
import datetime

class Mindmap:
  '''
  Mindmap is the main module used to create, write, read, or delete a note.

  Args:  
      notebook (str): The notebook you want to use. Default is `note`
      base_dir (str): Directory for your notes. Default is `~/docs/notes/`

  Attributes:  
      notebook (str): The notebook you want to use. Default is `note`
      base_dir (str): Directory for your notes. Default is `~/docs/notes/`
      file_path (str): Path to the current notebook file

  Examples:
  ```python
      import Mindmap
      mm = Mindmap(notebook='work_notes')
      mm.newNote()
  ```
  '''
  def __init__(self, notebook='note', base_dir=os.environ.get('HOME') + '/docs/notes/'):
    '''Initialize the object with notebook and base directory'''
    self.base_dir = base_dir
    self.notebook = notebook
    self.file_path = base_dir + notebook
  def __str__(self):
    '''Return a string representation of the class'''
    return f"Mindmap"
  def __repr__(self):
    '''Return a detailed string representation of the class'''
    return f"Class: {__class__}\nFile: {__file__}\nName: {__name__}"

  def menu(self):
    '''
    Display the main menu and handle user interaction.

    This method provides a command-line interface for creating, reading,
    deleting notes, and switching notebooks.

    Examples:  
    ```python
        import Mindmap
        mm = Mindmap()
        mm.menu()
    ```
    '''
    menu = f'''
    Mindmap Menu:
    1 = note
    2 = list
    3 = delete
    4 = notebook
    0 = quit
    '''
    print(menu)
    while True:
      entry = ''
      while entry == '':
        entry = input(' $ ')

      if entry == '1':
        self.newNote()
      if entry == '2':
        self.readNote()
      if entry == '3':
        self.deleteNote()
      if entry == '4':
        self.newNotebook()
      if entry == '0':
        quit()

  def newNote(self):
    '''Create a new note in your notebook

    Prompts the user for input and appends it to the current notebook file.

    Returns:  
        int: The number of characters written (from note.write)
    '''
    entry = input('Note: ')
    data = ''
    if entry != '':
      with open(self.file_path, 'a') as note:
        data = note.write(f'- {entry}\n')
      print('Note added!')
    return data

  def readNote(self):
    '''Read notes from your notebook

    Displays all notes in the current notebook. If the notebook doesn't exist,
    an error message is displayed.

    Example:  
    ```python
        mm.readNote()
    ```
    '''
    try:
      with open(self.file_path, 'r') as data:
        print(f'Notebook: {self.notebook} ')
        for n, t in enumerate(data.readlines(), 1):
          print(n, t[:-1])
    except:
      print(f'No {self.notebook} notebook found.')

  def deleteNote(self):
    '''Delete a note from your notebook

    Reads the current notebook, then prompts the user to specify which note
    to delete by its line number.

    Example:  
    ```python
        mm.deleteNote()
    ```
    '''
    self.readNote()
    entry = input('Delete: ')
    ptr = 1
    if entry != '':
      with open(self.file_path, 'r') as f:
        data = f.readlines()
      with open(self.file_path, 'w') as f:
        for d in data:
          #if d.find(entry) == -1:
          if ptr != int(entry):
            f.write(d)
          ptr += 1
        print('Note', entry, 'deleted!')

  def newNotebook(self):
    '''Create a new notebook

    Prompts the user for a new notebook name and updates the current notebook
    attribute.

    Example:  
    ```python
        mm.newNotebook()
    ```
    '''
    self.notebook = input('Notebook: ')
    self.file_path = self.base_dir + self.notebook
    print(self.notebook)
