const express = require('express');
const app = express();

app.use(express.json());

const PORT = 3000;

let libros = [
  { id: 1, titulo: 'El principito', autor: 'Antoine de Saint-Exupéry', stock: 3 },
  { id: 2, titulo: 'Cien años de soledad', autor: 'Gabriel García Márquez', stock: 2 }
];

app.get('/libros', (req, res) => {
  res.json(libros);
});

app.get('/libros/:id', (req, res) => {
  const id = parseInt(req.params.id);
  const libro = libros.find(l => l.id === id);

  if (!libro) {
    return res.status(404).json({ mensaje: 'Libro no encontrado' });
  }

  res.json(libro);
});

app.post('/libro', (req, res) => {
  const { id, titulo, autor, stock } = req.body;

  if (id == null || !titulo || !autor || stock == null) {
    return res.status(400).json({ mensaje: 'Faltan datos del libro' });
  }

  const existe = libros.find(l => l.id === id);
  if (existe) {
    return res.status(400).json({ mensaje: 'Ya existe un libro con ese id' });
  }

  const nuevoLibro = { id, titulo, autor, stock };
  libros.push(nuevoLibro);

  res.status(201).json({
    mensaje: 'Libro agregado correctamente',
    libro: nuevoLibro
  });
});

app.listen(PORT, () => {
  console.log(`Servicio de catálogo corriendo en http://localhost:${PORT}`);
});