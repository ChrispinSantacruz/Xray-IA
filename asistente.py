"""
Asistente inteligente para consultas sobre normativa de objetos peligrosos
en seguridad aeroportuaria
"""

class AsistenteNormativa:
    """
    Asistente que proporciona información sobre normativa de objetos peligrosos
    """
    
    def __init__(self):
        """Inicializa la base de conocimiento del asistente"""
        self.base_conocimiento = {
            'armas': {
                'prohibido': True,
                'descripcion': 'Armas de fuego, pistolas, rifles y cualquier tipo de arma',
                'normativa': 'Las armas de fuego están estrictamente prohibidas en el equipaje de mano y deben ser declaradas y transportadas según regulaciones específicas en equipaje facturado con permisos especiales.',
                'categoria': 'PROHIBIDO - Requiere declaración especial',
                'accion': 'Retener inmediatamente y contactar autoridades de seguridad'
            },
            'arma blanca': {
                'prohibido': True,
                'descripcion': 'Cuchillos, navajas, tijeras, espadas y objetos cortantes',
                'normativa': 'Los objetos cortantes están prohibidos en equipaje de mano. Algunos objetos pueden transportarse en equipaje facturado si cumplen ciertos requisitos de tamaño y embalaje.',
                'categoria': 'PROHIBIDO en equipaje de mano',
                'accion': 'Retener si está en equipaje de mano. Verificar normativa para equipaje facturado.'
            },
            'líquido': {
                'prohibido': False,
                'descripcion': 'Líquidos, geles, cremas y aerosoles',
                'normativa': 'Los líquidos en equipaje de mano están restringidos a contenedores de máximo 100ml cada uno, dentro de una bolsa transparente de 1 litro. Límite total: 1 litro por persona.',
                'categoria': 'RESTRINGIDO - Máximo 100ml por contenedor',
                'accion': 'Verificar tamaño del contenedor. Si excede 100ml, retener o solicitar facturación.'
            },
            'explosivos': {
                'prohibido': True,
                'descripcion': 'Explosivos, fuegos artificiales, bengalas',
                'normativa': 'Estrictamente prohibidos en cualquier tipo de equipaje.',
                'categoria': 'PROHIBIDO ABSOLUTO',
                'accion': 'RETENER INMEDIATAMENTE Y CONTACTAR AUTORIDADES'
            },
            'sustancias químicas': {
                'prohibido': True,
                'descripcion': 'Sustancias químicas peligrosas, venenos, materiales corrosivos',
                'normativa': 'Prohibidas en equipaje de mano. Algunas pueden transportarse en equipaje facturado con restricciones específicas.',
                'categoria': 'PROHIBIDO',
                'accion': 'Retener y verificar tipo específico de sustancia'
            },
            'baterías': {
                'prohibido': False,
                'descripcion': 'Baterías de litio y pilas',
                'normativa': 'Las baterías de litio están permitidas en equipaje de mano con restricciones de capacidad (máximo 100Wh por batería). Prohibidas en equipaje facturado si exceden ciertos límites.',
                'categoria': 'RESTRINGIDO',
                'accion': 'Verificar capacidad de la batería'
            }
        }
    
    def consultar(self, pregunta):
        """
        Procesa una consulta del usuario y devuelve información relevante
        
        Args:
            pregunta: Texto de la consulta del usuario
            
        Returns:
            str: Respuesta del asistente
        """
        pregunta_lower = pregunta.lower()
        
        # Buscar palabras clave en la pregunta
        categorias_encontradas = []
        
        for categoria, info in self.base_conocimiento.items():
            if categoria in pregunta_lower:
                categorias_encontradas.append((categoria, info))
        
        # Si no se encontró ninguna categoría específica, buscar palabras clave
        if not categorias_encontradas:
            palabras_clave = {
                'arma': 'armas',
                'pistola': 'armas',
                'rifle': 'armas',
                'cuchillo': 'arma blanca',
                'navaja': 'arma blanca',
                'tijera': 'arma blanca',
                'líquido': 'líquido',
                'gel': 'líquido',
                'crema': 'líquido',
                'aerosol': 'líquido',
                'explosivo': 'explosivos',
                'bomba': 'explosivos',
                'químico': 'sustancias químicas',
                'batería': 'baterías',
                'pila': 'baterías'
            }
            
            for palabra, categoria in palabras_clave.items():
                if palabra in pregunta_lower:
                    if categoria in self.base_conocimiento:
                        categorias_encontradas.append((categoria, self.base_conocimiento[categoria]))
                    break
        
        # Generar respuesta
        if categorias_encontradas:
            respuesta = "📋 **INFORMACIÓN DE NORMATIVA**\n\n"
            
            for categoria, info in categorias_encontradas:
                respuesta += f"**{categoria.upper()}**\n"
                respuesta += f"Descripción: {info['descripcion']}\n"
                respuesta += f"Categoría: {info['categoria']}\n"
                respuesta += f"Normativa: {info['normativa']}\n"
                respuesta += f"Acción recomendada: {info['accion']}\n\n"
            
            return respuesta
        else:
            # Respuesta genérica
            return self._respuesta_generica(pregunta_lower)
    
    def _respuesta_generica(self, pregunta):
        """Genera una respuesta genérica cuando no se encuentra información específica"""
        respuestas_genericas = {
            'prohibido': 'Los objetos prohibidos incluyen: armas de fuego, armas blancas, explosivos, sustancias químicas peligrosas. ¿Hay algún objeto específico sobre el que desea consultar?',
            'permitido': 'Los objetos permitidos deben cumplir con las restricciones de tamaño y cantidad. Los líquidos están limitados a 100ml por contenedor en equipaje de mano.',
            'normativa': 'La normativa aeroportuaria establece restricciones sobre objetos peligrosos, líquidos, armas y explosivos. ¿Sobre qué objeto específico desea información?',
            'ayuda': 'Puedo ayudarle con información sobre normativa de objetos peligrosos en seguridad aeroportuaria. Puede preguntar sobre armas, cuchillos, líquidos, explosivos, baterías, etc.',
            'default': 'Soy un asistente de normativa de seguridad aeroportuaria. Puedo proporcionarle información sobre objetos prohibidos y restringidos. Por favor, especifique sobre qué objeto desea consultar (armas, líquidos, cuchillos, etc.).'
        }
        
        for palabra, respuesta in respuestas_genericas.items():
            if palabra in pregunta:
                return respuesta
        
        return respuestas_genericas['default']
    
    def obtener_info_objeto(self, nombre_objeto):
        """
        Obtiene información específica sobre un objeto detectado
        
        Args:
            nombre_objeto: Nombre del objeto detectado
            
        Returns:
            dict: Información sobre el objeto
        """
        nombre_lower = nombre_objeto.lower()
        
        # Mapeo de objetos detectados a categorías
        mapeo = {
            'gun': 'armas',
            'pistol': 'armas',
            'rifle': 'armas',
            'weapon': 'armas',
            'firearm': 'armas',
            'knife': 'arma blanca',
            'scissors': 'arma blanca',
            'blade': 'arma blanca',
            'sword': 'arma blanca',
            'bottle': 'líquido',
            'liquid': 'líquido'
        }
        
        categoria = None
        for obj, cat in mapeo.items():
            if obj in nombre_lower:
                categoria = cat
                break
        
        if categoria and categoria in self.base_conocimiento:
            return self.base_conocimiento[categoria]
        else:
            return {
                'prohibido': None,
                'descripcion': f'Objeto detectado: {nombre_objeto}',
                'normativa': 'Verificar manualmente la normativa específica para este objeto.',
                'categoria': 'REVISAR MANUALMENTE',
                'accion': 'Revisar objeto y consultar normativa específica'
            }
    
    def listar_objetos_prohibidos(self):
        """Devuelve una lista de todos los objetos prohibidos"""
        lista = []
        for categoria, info in self.base_conocimiento.items():
            if info['prohibido']:
                lista.append({
                    'categoria': categoria,
                    'descripcion': info['descripcion'],
                    'accion': info['accion']
                })
        return lista




