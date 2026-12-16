def duracion(segundos):
    horas = segundos // 3600   
    minutos = (segundos % 3600) // 60       # quito las horas y lo que sobra lo paso a minutos
    segundos = segundos % 60        # segundos que sobran al quitar los minutos
    if horas > 0:       # si llega a una hora, lo devuelvo como h:mm:ss
            return f"{horas}:{minutos:02d}:{segundos:02d}"          # :02d pone siempre dos cifras (5 -> 05)
        return f"{minutos}:{segundos:02d}"      # si no llega a una hora, lo devuelvo como m:ss


class Cancion:
    def __init__(self, id, titulo, artista, duracion):
         # guardo cada dato dentro del objeto
          self.id = id
          self.titulo = titulo
          self.artista = artista
          self.duracion = duracion  # en segundos

    def __str__(self):
      return f"{self.id} {self.titulo} - {self.artista} ({duracion(self.duracion)})"