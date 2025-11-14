import graphviz

# Buat diagram class untuk sistem perpustakaan
dot = graphviz.Digraph(comment='Diagram Class Perpustakaan', format='png', engine='dot')
# Set executable path for Windows
import os
os.environ["PATH"] += os.pathsep + r"C:\Program Files\Graphviz\bin"

# Node untuk LibraryItem (abstract)
dot.node('LibraryItem', '''LibraryItem (Abstract)
- __item_id: int
- _title: str
+ item_id: property
+ title: property
+ display_info(): abstract''')

# Node untuk Book
dot.node('Book', '''Book
- _author: str
+ author: property
+ display_info(): str''')

# Node untuk Magazine
dot.node('Magazine', '''Magazine
- _issue_number: str
+ issue_number: property
+ display_info(): str''')

# Node untuk Library
dot.node('Library', '''Library
- _items: list
+ add_item(item): void
+ display_items(): void
+ search_item(query): list''')

# Edges untuk inheritance
dot.edge('LibraryItem', 'Book', label='inherits')
dot.edge('LibraryItem', 'Magazine', label='inherits')

# Render dan simpan sebagai PNG
dot.render('class_diagram', view=False)
print("Diagram class telah dibuat sebagai class_diagram.png")