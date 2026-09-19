#!/bin/env python

if __name__ == '__main__':
  try:
    from __init__ import Mindmap
    Mindmap().menu()
  except:
    from mindmap.__init__ import Mindmap
    Mindmap().menu()