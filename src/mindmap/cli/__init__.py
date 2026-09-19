'''
CLI interface 
'''

import click as c
from mindmap.__init__ import __version__, Mindmap

mindmap = Mindmap()

@c.group()
@c.version_option(__version__)
def cli():
  '''Manage your notes from the CLI'''
  pass

@cli.command('new', help=f"Create a new note to {mindmap.base_dir}")
#@c.option('-t', '--table', required=True, help='The table to generate a report for', default='rawMaterials')
def newNote():
  '''Make a new note'''
  mindmap.newNote()
  
@cli.command('read', help=f"Read notebook located at {mindmap.base_dir}")
def readNote():
  '''Read a note'''
  mindmap.readNote()

@cli.command('delete', help=f"Delete note located at {mindmap.base_dir}")
def deleteNote():
  '''Delete a note'''
  mindmap.deleteNote()

@cli.command('notebook', help=f"Create a new notebook located at {mindmap.base_dir}")
def newNotebook():
  '''Make a new notebook'''
  mindmap.newNotebook()
