
**main.py**
```python
import pandas as pd

vendas = [
    ('Eletrônicos', 1200),
    ('Móveis', 800),
    ('Eletrônicos', 900),
    ('Livros', 150),
    ('Móveis', 400)
]

df = pd.DataFrame(vendas, columns=['Categoria', 'Valor'])
total_por_categoria = df.groupby('Categoria')['Valor'].sum()
print(total_por_categoria)