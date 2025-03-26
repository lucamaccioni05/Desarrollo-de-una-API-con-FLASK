import requests
from datetime import date

def get_url(year):
    return f"https://nolaborables.com.ar/api/v2/feriados/{year}"

months = ['Enero','Febrero','Marzo','Abril','Mayo','Junio','Julio','Agosto',
          'Septiembre','Octubre','Noviembre','Diciembre']
days = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 
        'Sábado', 'Domingo']

def day_of_week(day, month, year):
    return days[date(year, month, day).weekday()]

class NextHoliday:
    def __init__(self):
        self.loading = True
        self.year = date.today().year
        self.holiday = None

    def set_next(self, holidays, kind=None):
        now = date.today()
        today = {
            'day': now.day,
            'month': now.month
        }

        holiday = next(
            (h for h in holidays if h['mes'] == today['month'] 
             and h['dia'] > today['day'] 
             or h['mes'] > today['month'] 
             and (kind is None or h['tipo'] == kind)),
            holidays[0]
        )

        self.loading = False
        self.holiday = holiday

    def fetch_holidays(self):
        response = requests.get(get_url(self.year))
        data = response.json()
        self.set_next(data)

    def render(self):
        if self.loading:
            print("Buscando...")
        else:
            print("Próximo feriado")
            print(self.holiday['motivo'])
            print("Fecha:")
            print(day_of_week(self.holiday['dia'], 
                              self.holiday['mes'], self.year))
            print(self.holiday['dia'])
            print(months[self.holiday['mes'] - 1])
            print("Tipo:")

            print(self.holiday['tipo'])
    
    
    def buscar_proximo_feriado_por_tipo(self, tipo):
        #Nuevo método para buscar el próximo feriado por tipo
        response = requests.get(get_url(self.year))
        data = response.json()
        print(data)
        #tipos_disponibles= set(h['tipo'].lower() for h in data)
        #print ("Tipos de feriados disponibles : ", tipos_disponibles) 
        

        # Filtra los feriados por tipo
        feriados_del_tipo = [h for h in data if h['tipo'].lower() == tipo.lower()]
        #print (feriados_del_tipo)

        if feriados_del_tipo:
            # Ordena los feriados por fecha y devuelve el primero que sea después de hoy
            today = date.today()
            feriados_futuros = [
                h for h in feriados_del_tipo if (h['mes'] > today.month) or 
                (h['mes'] == today.month and h['dia'] > today.day)
            ]

            if feriados_futuros:
                # Si encontramos feriados futuros, tomamos el primero
                self.holiday = feriados_futuros[0]
                self.loading = False
                return self.holiday
            else:
                return None  # No hay feriados futuros del tipo
        else:
            return None  # No se encontraron feriados de ese tipo

next_holiday = NextHoliday()
next_holiday.fetch_holidays()
next_holiday.render()

