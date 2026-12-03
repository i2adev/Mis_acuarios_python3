"""
Autor:      Inigo Iturriagaetxebarria
Fecha:      16/09/2025
Comentarios:
    Módulo que contiene la clase Paginator, que se encarga de manejar
    los datos paginados de las entidades.
"""


class InsertCmd:
    """
    CLase que contiene los comandos de inserción de los datos
    esenciales.
    """

    # Unidad del contenido
    INSERTAR_UNIDAD_CONTENIDO = """
    INSERT INTO UNIDADES_CONTENIDO (UNIDAD_CONTENIDO, SIMBOLO, DESCRIPCION) VALUES
    ('Mililitro', 'ml', 'Unidad de volumen equivalente a una milésima de litro.'),
    ('Litro', 'L', 'Unidad de volumen equivalente a un decímetro cúbico.'),
    ('Gramo', 'g', 'Unidad de masa equivalente a una milésima de kilogramo.'),
    ('Kilogramo', 'kg', 'Unidad básica de masa del Sistema Internacional.'),
    ('Miligramo', 'mg', 'Unidad de masa equivalente a una milésima de gramo.'),
    ('Microgramo', 'µg', 'Unidad de masa equivalente a una millonésima de gramo.'),
    ('Unidad', 'ud', 'Cantidad expresada en unidades individuales de producto.'),
    ('Cápsula', 'cáps.', 'Cantidad expresada en cápsulas individuales.'),
    ('Comprimido', 'comp.', 'Cantidad expresada en comprimidos individuales.'),
    ('Sobre', 'sobre', 'Cantidad expresada en sobres individuales.'),
    ('Pastilla', 'past.', 'Cantidad expresada en pastillas individuales.');
    """

    # Formato de consumible
    INSERT_FORMATO_CONSUMIBLE = """
    INSERT INTO FORMATOS_CONSUMIBLE (FORMATO, DESCRIPCION) VALUES
    ('Líquido', 'Producto en formato líquido'),
    ('Polvo', 'Producto en formato polvo'),
    ('Granulado', 'Producto granulado'),
    ('Pastillas', 'Producto en pastillas'),
    ('Tiras', 'Tiras reactivas para test'),
    ('Gotas', 'Reactivos en gotas'),
    ('Gel', 'Producto en formato gel'),
    ('Spray', 'Aplicación mediante spray');
    """

    # Tipos de consumible
    INSERT_TIPO_CONSUBIBLE = """
    INSERT INTO CATEGORIAS_CONSUMIBLE (CATEGORIA_CONSUMIBLE, DESCRIPCION) VALUES
    ('Tests', 'Kits y reactivos para medir parámetros del agua'),
    ('Acondicionadores', 'Productos para preparar y tratar el agua del acuario'),
    ('Antialgas', 'Productos destinados al control y eliminación de algas'),
    ('Bacterias', 'Cultivos bacterianos para filtración biológica y ciclado'),
    ('Fertilizantes', 'Aportes nutritivos para plantas acuáticas'),
    ('Medicacion', 'Tratamientos para enfermedades de peces e invertebrados'),
    ('Sales', 'Sales minerales para ajuste de parámetros y remineralización'),
    ('Reactivos', 'Sustancias químicas utilizadas en análisis o tratamientos'),
    ('Alimentos', 'Comida para peces e invertebrados'),
    ('Aditivos', 'Suplementos específicos como vitaminas o oligoelementos'),
    ('Clarificadores', 'Productos para mejorar la transparencia del agua'),
    ('Estabilizadores', 'Productos para estabilizar pH, KH, GH u otros parámetros'),
    ('Neutralizadores', 'Productos para neutralizar cloro, cloraminas o metales');
    """

    # Estados del proyecto
    INSERT_ESTADOS_PRYECTO = """
    INSERT INTO ESTADOS_PROYECTO (NOMBRE_ESTADO, DESCRIPCION) VALUES
    ('Planificación', 'Proyecto en fase de estudio y planificación'),
    ('En curso', 'Proyecto actualmente en ejecución'),
    ('Finalizado', 'Proyecto completado con éxito'),
    ('Cancelado', 'Proyecto interrumpido antes de su finalización');
    """

    # Sexos del animal
    INSERT_SEXOS_ANIMAL = """
    INSERT INTO SEXO_ANIMAL (SEXO_ANIMAL, DESCRIPCION) VALUES
    ('Macho', 'Animal de sexo masculino.'),
    ('Hembra', 'Animal de sexo femenino.'),
    ('Hermafrodita', 'Animal con órganos reproductores masculinos y femeninos.'),
    ('Intersexual', 'Individuo con características sexuales mixtas o no definidas claramente.'),
    ('Desconocido', 'Sexo del animal no identificado.');
    """

    # Niveles de nado
    INSERT_NIVELES_NADO = """
    INSERT INTO NIVELES_NADO (NIVEL_NADO, DESCRIPCION) VALUES
    ('Superficie', 'Peces que permanecen prácticamente en la lámina superficial del agua.'),
    ('Superior', 'Peces que nadan en la zona alta del acuario, cerca de la superficie.'),
    ('Medio-superior', 'Peces que se mueven entre la zona media y la superior.'),
    ('Medio', 'Peces que ocupan principalmente la zona central del acuario.'),
    ('Medio-inferior', 'Peces que se mueven entre la zona media y la inferior.'),
    ('Inferior', 'Peces que nadan en la parte baja del acuario.'),
    ('Fondo', 'Peces que permanecen en contacto directo con el sustrato o muy próximos a él.'),
    ('Todo el acuario', 'Peces que utilizan todos los niveles del acuario.');
    """

    # Dieta de la fauna
    INSERT_DIETAS_FAUNA = """
    INSERT INTO DIETAS_FAUNA (DIETA, DESCRIPCION) VALUES
    ('Herbívoro', 'Se alimenta principalmente de plantas, algas y vegetales.'),
    ('Carnívoro', 'Se alimenta de otros animales como insectos, crustáceos o peces pequeños.'),
    ('Omnívoro', 'Consume tanto alimentos de origen vegetal como animal.'),
    ('Planctívoro', 'Se alimenta principalmente de plancton suspendido en el agua.'),
    ('Detritívoro', 'Consume materia orgánica en descomposición y restos del fondo.'),
    ('Limpia-algas', 'Consume algas adheridas a superficies del acuario.'),
    ('Piscívoro', 'Se alimenta específicamente de otros peces.'),
    ('Frugívoro', 'Se alimenta de frutas y semillas.');
    """

    # Comportamiento de peces
    INSERT_COMPORTAMIENTOS_FAUNA = """
    INSERT INTO COMPORTAMIENTOS_FAUNA (COMPORTAMIENTO, DESCRIPCION) VALUES
    ('Pacífico', 'Convive sin problemas con otras especies, no muestra agresividad.'),
    ('Territorial', 'Defiende un área específica del acuario frente a otros peces.'),
    ('Agresivo', 'Ataca o acosa a otros peces con frecuencia.'),
    ('Sociable', 'Prefiere estar acompañado de otros peces de su especie o similares.'),
    ('Tímido', 'Se esconde o evita nadar en zonas abiertas.'),
    ('Depredador', 'Caza activamente a otros peces o invertebrados más pequeños.'),
    ('Activo', 'Nada constantemente y recorre todo el acuario.'),
    ('Nocturno', 'Más activo durante la noche y reposa durante el día.');
    """

    # Categorías de equipamiento
    INSERT_CATEGORIAS_EQUIPAMIENTO = """
    INSERT INTO CATEGORIAS_EQUIPAMIENTO (CATEGORIA_EQUIPAMIENTO, DESCRIPCION) 
    VALUES
    ('Filtración', 'Filtros internos, externos, de mochila, sump y accesorios relacionados'),
    ('Iluminación', 'Pantallas LED, fluorescentes, HQI y sistemas de control'),
    ('Calefacción', 'Calentadores sumergibles, externos y termostatos'),
    ('Refrigeración', 'Enfriadores, ventiladores y controladores de temperatura'),
    ('CO2', 'Botellas, difusores, válvulas, controladores y accesorios para CO2'),
    ('Aireación', 'Compresores de aire, piedras difusoras y tuberías'),
    ('Bombas', 'Bombas de recirculación, retorno, movimiento y wavemakers'),
    ('Test y Medición', 'Test químicos, medidores digitales, refractómetros, pH-metros, etc.'),
    ('Decoración Técnica', 'Fondos, soportes, sistemas de iluminación decorativa'),
    ('Otros', 'Cualquier equipamiento no incluido en las categorías anteriores');
    """

    # Materiales de urna
    INSERT_MATERIALES_URNA = """
    INSERT INTO MATERIALES_URNA (MATERIAL, DESCRIPCION) VALUES
    ('Cristal', 'Material transparente, resistente y con excelente visibilidad. Es el más común en acuarios domésticos.'),
    ('Cristal óptico', 'Vidrio de alta transparencia y bajo contenido en hierro, ofrece una visión más clara y sin tinte verdoso.'),
    ('Acrílico', 'Ligero y resistente a impactos. Permite formas curvas, pero es más propenso a rayarse.'),
    ('Vidrio templado', 'Más resistente que el cristal estándar. Se utiliza para mayor seguridad.'),
    ('Vidrio laminado', 'Formado por capas unidas con película plástica para evitar desprendimiento en caso de rotura.'),
    ('Policarbonato', 'Plástico muy resistente a impactos, pero menos transparente que el acrílico.');
    """

    # Subcategorías de incidencia
    INSERT_SUBCATEGORIAS_INCIDENCIA = """
    INSERT INTO SUBCATEGORIAS_INCIDENCIA (ID_CATEGORIA, NOMBRE_SUBCATEGORIA, DESCRIPCION) VALUES
    -- Problemas de agua (ID 10001)
    (10001, 'pH incorrecto', 'Nivel de pH fuera del rango recomendado para los peces'),
    (10001, 'Amoniaco elevado', 'Presencia de amoníaco por encima de niveles seguros'),
    (10001, 'Nitritos elevados', 'Nivel de nitritos que puede dañar a los peces'),
    (10001, 'Nitratos elevados', 'Acumulación de nitratos por falta de cambios de agua'),
    (10001, 'Temperatura inadecuada', 'Temperatura del agua fuera del rango óptimo'),
    (10001, 'Agua turbia', 'Poca claridad del agua debido a bacterias o partículas'),
    
    -- Problemas biológicos (ID 10002)
    (10002, 'Peces enfermos', 'Signos visibles de enfermedades en los peces'),
    (10002, 'Plantas en mal estado', 'Plantas con hojas podridas o sin crecimiento'),
    (10002, 'Algas excesivas', 'Presencia descontrolada de algas en el acuario'),
    (10002, 'Parásitos visibles', 'Presencia de parásitos como puntos blancos, gusanos, etc.'),
    
    -- Problemas técnicos (ID 10003)
    (10003, 'Filtro dañado', 'El filtro ha dejado de funcionar o funciona mal'),
    (10003, 'Iluminación defectuosa', 'Luces fundidas o mal configuradas'),
    (10003, 'Calentador averiado', 'Calentador no funciona o calienta en exceso'),
    (10003, 'Fugas en sistema CO2', 'Sistema de CO2 con escapes o mal calibrado'),
    
    -- Problemas estructurales (ID 10004)
    (10004, 'Fugas de agua', 'Agua saliendo por fisuras o bordes'),
    (10004, 'Cristales rayados o rotos', 'Daños físicos en los cristales del acuario'),
    (10004, 'Tapa o soporte dañado', 'Problemas con la tapa o estructura del acuario'),
    
    -- Problemas de comportamiento (ID 10005)
    (10005, 'Agresividad entre peces', 'Conflictos territoriales o ataques'),
    (10005, 'Falta de actividad', 'Peces inactivos o apáticos'),
    (10005, 'Comportamientos anómalos', 'Nadado errático, raspado contra objetos, etc.');
    """

    # Categorías de incidencia
    INSERT_CATEGORIAS_INCIDENCIA = """
    INSERT INTO CATEGORIAS_INCIDENCIA (CATEGORIA_INCIDENCIA, OBSERVACIONES) VALUES
    ('Problemas de agua', 'Incidencias relacionadas con parámetros o condiciones del agua'),
    ('Problemas biológicos', 'Enfermedades o alteraciones en los seres vivos del acuario'),
    ('Problemas técnicos', 'Fallos en los equipos o sistemas del acuario'),
    ('Problemas estructurales', 'Daños físicos en el acuario o su entorno'),
    ('Problemas de comportamiento', 'Comportamientos anómalos observados en los peces');
    """

    # Subcategorías de acuario
    INSERT_SUBCATEGORIAS_ACUARIO = """
    INSERT INTO SUBCATEGORIAS_ACUARIO (ID_CATEGORIA_ACUARIO, SUBCATEGORIA_ACUARIO, OBSERVACIONES) VALUES
    (10001, 'Plantado', 'Optimizado para el crecimiento de plantas acuáticas. Requiere luz intensa, CO₂ y sustrato fértil.'),
    (10001, 'Comunitario', 'Contiene varias especies de peces de agua dulce compatibles entre sí.'),
    (10001, 'Específico', 'Dedicado a una única especie o grupo. Facilita el cuidado y reproducción.'),
    (10001, 'Biotopo', 'Recrea un hábitat natural específico (Amazonas, África, Asia, etc.).'),
    (10002, 'Arrecife (reef)', 'Especializado en corales vivos. Muy exigente en iluminación, química del agua y mantenimiento.'),
    (10003, 'Acuaterrario (paludario)', 'Mezcla zona terrestre y acuática. Ideal para anfibios, reptiles y ciertas plantas.'),
    (10003, 'Nanoacuario', 'Acuarios de tamaño reducido (menos de 40 L), tanto dulce como salado. Estéticos y compactos.');
    """

    # Categorías de acuario
    INSERT_CATEGORIAS_ACUARIO = """
    INSERT INTO CATEGORIAS_ACUARIO (CATEGORIA_ACUARIO, OBSERVACIONES) VALUES
    ('Agua dulce', 'El más común y fácil de mantener. Contiene peces y plantas de agua dulce.'),
    ('Agua salada', 'Contiene peces marinos y, en algunos casos, invertebrados. Requiere preparación y experiencia.'),
    ('Otros sistemas híbridos', '');
    """

    # Marcas comerciales
    INSERT_MARCAS_COMERCIALES = """
    INSERT INTO MARCAS_COMERCIALES (MARCA, DIRECCION, COD_POSTAL, POBLACION, PROVINCIA, ID_PAIS, OBSERVACIONES)
    VALUES
    ('EHEIM', 'Plochinger Straße 54', '73779', 'Deizisau', 'Baden-Württemberg', 10003, 'Líder en filtros externos. Muy fiable.'),
    ('Tetra', 'Herrenteich 78', '49324', 'Melle', 'Baja Sajonia', 10003, 'Comida, acondicionadores, y test.'),
    ('Fluval', '20500 Transcanada Hwy', 'H9X 0A2', 'Baie d’Urfé', 'Quebec', 10035, 'Línea premium de Hagen.'),
    ('JBL', 'Dieselstr. 3', '67141', 'Neuhofen', 'Renania-Palatinado', 10003, 'Muy reconocida por sus test y filtración.'),
    ('Sera', 'Borsigstraße 49', '52525', 'Heinsberg', 'Renania del Norte-Westfalia', 10003, 'Test, alimentos, y productos de tratamiento.'),
    ('Aquael', 'Krasnowolska 50', '03-654', 'Varsovia', 'Mazowieckie', 10140, 'Filtros e iluminación para acuario dulce.'),
    ('Seachem', '1000 Seachem Dr', '30650', 'Madison', 'Georgia', 10059, 'Química avanzada. Muy valorada.'),
    ('API', '50 E Hamilton St', '18914', 'Chalfont', 'Pensilvania', 10059, 'Especialista en test y tratamientos.'),
    ('ADA', '2-6-1-5 Matsubara', '950-0861', 'Niigata', 'Prefectura de Niigata', 10092, 'Referente mundial en aquascaping.'),
    ('Dennerle', 'Industriestr. 5', '66981', 'Münchweiler', 'Renania-Palatinado', 10003, 'Fertilizantes, nano acuarios, plantas.'),
    ('Red Sea', 'Kibbutz Eilot', '88805', 'Eilot', 'Distrito Sur (Eilat)', 10089, 'Sistemas integrales para arrecife.'),
    ('Resun', 'Zhongshan, Guangdong', NULL, 'Zhongshan', 'Guangdong', 10039, 'Bombas, filtros y aireadores. Económicos.'),
    ('Boyu', 'Shunde, Foshan, Guangdong', NULL, 'Foshan', 'Guangdong', 10039, 'Acuarios, aireadores, iluminación.'),
    ('Aquaforest', 'ul. Mazurska 20', '43-300', 'Bielsko-Biała', 'Voivodato de Silesia', 10140, 'Suplementos y sales para acuarios marinos.'),
    ('Tunze', 'Seeshaupter Str. 68', '82377', 'Penzberg', 'Baviera', 10003, 'Equipos para acuario marino de alta gama.'),
    ('Giesemann', 'Im Gewerbepark 24–26', '52388', 'Nörvenich', 'Renania del Norte-Westfalia', 10003, 'Iluminación profesional (LED, T5).'),
    ('Korallen-Zucht', 'Golling 16', '83435', 'Bad Reichenhall', 'Baviera', 10003, 'Método ZEOvit para arrecife.'),
    ('Aquamedic', 'Gewerbepark 24', '49143', 'Bissendorf', 'Baja Sajonia', 10003, 'Skimmers, iluminación y bombas.'),
    ('Hailea', 'Shenzhen, Guangdong', NULL, 'Shenzhen', 'Guangdong', 10039, 'Enfriadores, aireadores y filtros.'),
    ('Ocean Nutrition', 'Plassendale 1', '8400', 'Oostende', 'Flandes Occidental', 10018, 'Alimentación congelada y seca.'),
    ('Tropical', 'ul. Opolska 25', '41-507', 'Chorzów', 'Voivodato de Silesia', 10140, 'Acondicionadores, comida y productos técnicos.'),
    ('Zolux', '217 rue de la Marlièrel', '59700', 'Marcq-en-Barœul', 'Alta Francia (Hauts-de-France)', 10066, 'Productos generalistas con línea acuariófila.'),
    ('Prodibio', 'Technopôle Château-Gombert', '13013', 'Marsella', 'Provenza-Alpes-Costa Azul', 10066, 'Ampollas y suplementos para acuarios de arrecife.'),
    ('Aquatlantis', 'Parque Industrial de Guimarães', NULL, 'Guimarães', 'Braga', 10141, 'Acuarios completos con mueble e iluminación.'),
    ('Interpet', 'Vincent Ln', 'RH4 3YX', 'Dorking', 'Surrey', 10142, 'Marca histórica británica.'),
    ('Hikari', 'Himeji', '670-0944', 'Himeji', 'Prefectura de Hyōgo', 10092, 'Muy reconocida en alimentos premium.'),
    ('Atman', 'Guangzhou, Guangdong', NULL, 'Guangzhou', 'Guangdong', 10039, 'Bombas, filtros y equipamiento accesible.'),
    ('Blue Life USA', '2700 Business Center Dr #130', '77584', 'Pearland', 'Texas', 10059, 'Resinas, aditivos y soluciones para marino.'),
    ('Deltec', 'Gutenbergstraße 7', '28844', 'Weyhe', 'Baja Sajonia', 10003, 'Skimmers y equipos para reef exigentes.'),
    ('Reef Octopus', 'CoralVue Inc., 20108', '70433', 'Covington', 'Luisiana', 10059, 'Skimmers, bombas, reactores.'),
    ('Nyos', 'Gärtnerstr. 62', '80992', 'Múnich', 'Baviera', 10003, 'Marca moderna con diseño elegante.'),
    ('Fauna Marin', 'Steinbeisstr. 1', '73614', 'Schorndorf', 'Baden-Württemberg', 10003, 'Test, suplementos y productos reef premium.'),
    ('Hagen', '20500 TransCanada Hwy', 'H9X 0A2', 'Baie d’Urfé', 'Quebec', 10035, 'Grupo multinacional. Dueño de Fluval, Marina y Nutrafin.'),
    ('Marina', '20500 TransCanada Hwy', 'H9X 0A2', 'Baie d’Urfé', 'Quebec', 10035, 'Línea básica de acuarios y accesorios.'),
    ('Nutrafin', '20500 TransCanada Hwy', 'H9X 0A2', 'Baie d’Urfé', 'Quebec', 10035, 'Test kits y acondicionadores.'),
    ('Ocean Free', 'No. 71 Jalan Lekar', '698950', 'Singapur', '-', 10161, 'Alimentos y productos técnicos. Alta presencia en Asia.');
    """

    # Tipos de filtro
    INSERT_TIPOS_FILTRO = """
    INSERT INTO TIPOS_FILTRO (TIPO_FILTRO, OBSERVACIONES) VALUES
    ('Filtro de esponja', 'Ideal para acuarios pequeños o de cría; bajo flujo y oxigenación suave.'),
    ('Filtro de cascada', 'Fácil de instalar; combina filtración mecánica, biológica y química.'),
    ('Filtro interno', 'Sumergido dentro del acuario; buena opción para acuarios medianos.'),
    ('Filtro externo', 'Alta capacidad de filtración; ideal para acuarios grandes.'),
    ('Filtro de fondo', 'Funciona mediante una placa bajo el sustrato; menos común actualmente.'),
    ('Filtro canister', 'Tipo de filtro externo presurizado, excelente capacidad de carga filtrante.'),
    ('Filtro de mochila', 'También llamado "de cascada"; se cuelga en el borde del acuario.'),
    ('Filtro UV', 'Usa luz ultravioleta para eliminar algas, bacterias y parásitos en suspensión.'),
    ('Filtro de lecho fluido', 'Alta eficiencia biológica; el material filtrante se mueve en suspensión.'),
    ('Filtro de sump', 'Sistema personalizado fuera del acuario principal; común en acuarios marinos.'),
    ('Filtro de aire', 'Usa burbujeo de aire para mover el agua a través del material filtrante.'),
    ('Filtro de movimiento lento', 'Filtración natural; muy usado en acuarios plantados tipo Walstad.'),
    ('Filtro Hamburg Mattenfilter', 'Filtro de esponja de gran superficie, muy usado en cría y gambarios.');
    """

    # Tasas de crecimiento
    INSERT_TASAS_CRECIMIENTO = """
    INSERT INTO TASAS_CRECIMIENTO (CRECIMIENTO, DESCRIPCION) VALUES
    ('Lenta', 'Crecimiento muy pausado, requiere poco mantenimiento y poda mínima.'),
    ('Media-lenta', 'Crecimiento moderadamente lento, mantenimiento bajo.'),
    ('Media', 'Crecimiento equilibrado, adecuado para la mayoría de acuarios.'),
    ('Media-rápida', 'Crecimiento activo, ayuda al control de nutrientes.'),
    ('Rápida', 'Crecimiento muy veloz, requiere podas frecuentes y control constante.');
    """

    # Requerimientos de CO2
    INSERT_REQUERIMIENTOS_CO2 = """
    INSERT INTO REQUERIMIENTOS_CO2 (REQUERIMIENTO_CO2, DESCRIPCION) VALUES
    ('Ninguno', 'No requiere adición de CO2 para su desarrollo.'),
    ('Bajo', 'Puede beneficiarse ligeramente de CO2, pero no es necesario.'),
    ('Medio-bajo', 'Requiere pequeñas cantidades de CO2 para un crecimiento óptimo.'),
    ('Medio', 'Desarrolla mejor con un aporte moderado de CO2.'),
    ('Medio-alto', 'Necesita un aporte constante de CO2 para un crecimiento adecuado.'),
    ('Alto', 'Requiere niveles elevados y estables de CO2 para prosperar.');
    """

    # Requerimientos de iluminación
    INSERT_REQUERIMIENTOS_ILUMINACION = """
    INSERT INTO REQUERIMIENTOS_ILUMINACION (REQUERIMIENTO_ILUMINACION, DESCRIPCION) VALUES
    ('Baja', 'Requiere poca luz; ideal para acuarios con iluminación tenue o sin CO2.'),
    ('Media-baja', 'Tolera iluminación moderada-baja; crecimiento lento pero estable.'),
    ('Media', 'Requiere luz moderada; se recomienda iluminación estable.'),
    ('Media-alta', 'Necesita buena intensidad lumínica para un desarrollo óptimo.'),
    ('Alta', 'Requiere luz intensa; idealmente con CO2 y fotoperiodo controlado.');
    """

    # Posiciones den el acuario
    INSERT_POSICIONES_ACUARIO = """
    INSERT INTO POSICIONES_PLANTAS_ACUARIO (POSICION, DESCRIPCION) VALUES
    ('Primer plano', 'Plantas que se colocan en la parte frontal del acuario.'),
    ('Transición frontal', 'Zona entre el primer plano y el área media, usada para transiciones suaves de altura.'),
    ('Medio bajo', 'Parte delantera de la zona media del acuario.'),
    ('Medio', 'Plantas ubicadas en la zona central del acuario.'),
    ('Medio alto', 'Parte trasera de la zona media, cercana al fondo.'),
    ('Transición trasera', 'Zona entre el área media y el fondo del acuario.'),
    ('Fondo', 'Plantas que se sitúan en la parte trasera o fondo del acuario.'),
    ('Flotante', 'Plantas que flotan en la superficie del agua.'),
    ('Adherida', 'Plantas que se adhieren a piedras, troncos u otras superficies.');
    """

    # Grupos taxonómicos
    INSERT_GRUPOS_TAXONOMICOS = """
    INSERT INTO GRUPOS_TAXONOMICOS (GRUPO_TAXONOMICO, DESCRIPCION) VALUES
    ('Pez', 'Animales vertebrados acuáticos con aletas y branquias.'),
    ('Anfibio', 'Vertebrados con ciclo de vida acuático y terrestre, como ajolotes o ranas.'),
    ('Reptil', 'Vertebrados con escamas, como tortugas acuáticas.'),
    ('Crustáceo', 'Invertebrados con exoesqueleto, como gambas y cangrejos.'),
    ('Molusco', 'Invertebrados de cuerpo blando, como caracoles y almejas.'),
    ('Cnidario', 'Invertebrados con células urticantes, como anémonas y corales.'),
    ('Equinodermo', 'Invertebrados marinos como estrellas de mar y erizos.'),
    ('Anélido', 'Invertebrados segmentados como gusanos acuáticos.'),
    ('Porífero', 'Esponjas acuáticas filtradoras, principalmente marinas.'),
    ('Briozoo', 'Colonias de pequeños invertebrados filtradores.'),
    ('Otro', 'Animal no clasificado en los grupos anteriores.');
    """

    # Tipos de control de la iluminación
    INSERT_CONTROLES_ILUMINACON = """
    INSERT INTO CONTROLES_ILUMINACION (TIPO_CONTROL, DESCRIPCION) VALUES
    ('Manual', 'Encendido y apagado realizado directamente por el usuario.'),
    ('Temporizador mecánico', 'Dispositivo simple que activa y desactiva la luz a horas fijas.'),
    ('Temporizador digital', 'Permite configurar múltiples franjas horarias y ciclos de luz.'),
    ('Controlador externo', 'Dispositivo dedicado al control de iluminación, como TC420 o similares.'),
    ('Aplicación móvil', 'Control mediante app por conexión Wi-Fi o Bluetooth.'),
    ('Integración domótica', 'Sistema de automatización del hogar como Alexa, Google Home o Home Assistant.'),
    ('Sensor de luz', 'Encendido automático según nivel de luz ambiental.'),
    ('Integrado en el acuario', 'Parte de un sistema integrado que gestiona otros parámetros del acuario.');
    """

    # Tipos de iluminación
    INSERT_TIPOS_ILUMINACON = """
    INSERT INTO TIPOS_ILUMINACION (TIPO_ILUMINACION, DESCRIPCION) VALUES
    ('LED', 'Tecnología de bajo consumo y larga vida útil. Disponible en diferentes espectros.'),
    ('Fluorescente', 'Tubos T5 o T8, buena distribución de luz, común en acuarios tradicionales.'),
    ('HQI', 'Lámparas de halogenuros metálicos, alta intensidad, ideal para acuarios marinos.'),
    ('Halógeno', 'Iluminación incandescente con poco uso actual por bajo rendimiento.'),
    ('Actínica', 'Luz azulada utilizada para acuarios de arrecife o efecto visual.'),
    ('RGB', 'Combinación de LED rojos, verdes y azules para controlar espectro y color.'),
    ('Plasma', 'Alta intensidad, poco común y costosa.'),
    ('Solar', 'Luz natural dirigida o complementada con sistemas de domótica.');
    """

    # Paises
    INSERT_PAISES = """
    INSERT INTO PAISES (PAIS, CONTINENTE) VALUES
    ('Afganistán', 'Asia'),
    ('Albania', 'Europa'),
    ('Alemania', 'Europa'),
    ('Andorra', 'Europa'),
    ('Angola', 'África'),
    ('Antigua y Barbuda', 'América'),
    ('Arabia Saudita', 'Asia'),
    ('Argelia', 'África'),
    ('Argentina', 'América'),
    ('Armenia', 'Asia'),
    ('Australia', 'Oceanía'),
    ('Austria', 'Europa'),
    ('Azerbaiyán', 'Asia'),
    ('Bahamas', 'América'),
    ('Bangladés', 'Asia'),
    ('Barbados', 'América'),
    ('Baréin', 'Asia'),
    ('Bélgica', 'Europa'),
    ('Belice', 'América'),
    ('Benín', 'África'),
    ('Bielorrusia', 'Europa'),
    ('Birmania', 'Asia'),
    ('Bolivia', 'América'),
    ('Bosnia y Herzegovina', 'Europa'),
    ('Botsuana', 'África'),
    ('Brasil', 'América'),
    ('Brunéi', 'Asia'),
    ('Bulgaria', 'Europa'),
    ('Burkina Faso', 'África'),
    ('Burundi', 'África'),
    ('Bután', 'Asia'),
    ('Cabo Verde', 'África'),
    ('Camboya', 'Asia'),
    ('Camerún', 'África'),
    ('Canadá', 'América'),
    ('Catar', 'Asia'),
    ('Chad', 'África'),
    ('Chile', 'América'),
    ('China', 'Asia'),
    ('Chipre', 'Asia'),
    ('Colombia', 'América'),
    ('Comoras', 'África'),
    ('Corea del Norte', 'Asia'),
    ('Corea del Sur', 'Asia'),
    ('Costa de Marfil', 'África'),
    ('Costa Rica', 'América'),
    ('Croacia', 'Europa'),
    ('Cuba', 'América'),
    ('Dinamarca', 'Europa'),
    ('Dominica', 'América'),
    ('Ecuador', 'América'),
    ('Egipto', 'África'),
    ('El Salvador', 'América'),
    ('Emiratos Árabes Unidos', 'Asia'),
    ('Eritrea', 'África'),
    ('Eslovaquia', 'Europa'),
    ('Eslovenia', 'Europa'),
    ('España', 'Europa'),
    ('Estados Unidos', 'América'),
    ('Estonia', 'Europa'),
    ('Esuatini', 'África'),
    ('Etiopía', 'África'),
    ('Filipinas', 'Asia'),
    ('Finlandia', 'Europa'),
    ('Fiyi', 'Oceanía'),
    ('Francia', 'Europa'),
    ('Gabón', 'África'),
    ('Gambia', 'África'),
    ('Georgia', 'Asia'),
    ('Ghana', 'África'),
    ('Granada', 'América'),
    ('Grecia', 'Europa'),
    ('Guatemala', 'América'),
    ('Guinea', 'África'),
    ('Guinea-Bisáu', 'África'),
    ('Guinea Ecuatorial', 'África'),
    ('Guyana', 'América'),
    ('Haití', 'América'),
    ('Honduras', 'América'),
    ('Hungría', 'Europa'),
    ('India', 'Asia'),
    ('Indonesia', 'Asia'),
    ('Irak', 'Asia'),
    ('Irán', 'Asia'),
    ('Irlanda', 'Europa'),
    ('Islandia', 'Europa'),
    ('Islas Marshall', 'Oceanía'),
    ('Islas Salomón', 'Oceanía'),
    ('Israel', 'Asia'),
    ('Italia', 'Europa'),
    ('Jamaica', 'América'),
    ('Japón', 'Asia'),
    ('Jordania', 'Asia'),
    ('Kazajistán', 'Asia'),
    ('Kenia', 'África'),
    ('Kirguistán', 'Asia'),
    ('Kiribati', 'Oceanía'),
    ('Kuwait', 'Asia'),
    ('Laos', 'Asia'),
    ('Lesoto', 'África'),
    ('Letonia', 'Europa'),
    ('Líbano', 'Asia'),
    ('Liberia', 'África'),
    ('Libia', 'África'),
    ('Liechtenstein', 'Europa'),
    ('Lituania', 'Europa'),
    ('Luxemburgo', 'Europa'),
    ('Madagascar', 'África'),
    ('Malasia', 'Asia'),
    ('Malaui', 'África'),
    ('Maldivas', 'Asia'),
    ('Malí', 'África'),
    ('Malta', 'Europa'),
    ('Marruecos', 'África'),
    ('Mauricio', 'África'),
    ('Mauritania', 'África'),
    ('México', 'América'),
    ('Micronesia', 'Oceanía'),
    ('Moldavia', 'Europa'),
    ('Mónaco', 'Europa'),
    ('Mongolia', 'Asia'),
    ('Montenegro', 'Europa'),
    ('Mozambique', 'África'),
    ('Namibia', 'África'),
    ('Nauru', 'Oceanía'),
    ('Nepal', 'Asia'),
    ('Nicaragua', 'América'),
    ('Níger', 'África'),
    ('Nigeria', 'África'),
    ('Noruega', 'Europa'),
    ('Nueva Zelanda', 'Oceanía'),
    ('Omán', 'Asia'),
    ('Países Bajos', 'Europa'),
    ('Pakistán', 'Asia'),
    ('Palaos', 'Oceanía'),
    ('Panamá', 'América'),
    ('Papúa Nueva Guinea', 'Oceanía'),
    ('Paraguay', 'América'),
    ('Perú', 'América'),
    ('Polonia', 'Europa'),
    ('Portugal', 'Europa'),
    ('Reino Unido', 'Europa'),
    ('República Centroafricana', 'África'),
    ('República Checa', 'Europa'),
    ('República del Congo', 'África'),
    ('República Democrática del Congo', 'África'),
    ('República Dominicana', 'América'),
    ('Ruanda', 'África'),
    ('Rumanía', 'Europa'),
    ('Rusia', 'Europa'),
    ('Samoa', 'Oceanía'),
    ('San Cristóbal y Nieves', 'América'),
    ('San Marino', 'Europa'),
    ('San Vicente y las Granadinas', 'América'),
    ('Santa Lucía', 'América'),
    ('Santo Tomé y Príncipe', 'África'),
    ('Senegal', 'África'),
    ('Serbia', 'Europa'),
    ('Seychelles', 'África'),
    ('Sierra Leona', 'África'),
    ('Singapur', 'Asia'),
    ('Siria', 'Asia'),
    ('Somalia', 'África'),
    ('Sri Lanka', 'Asia'),
    ('Sudáfrica', 'África'),
    ('Sudán', 'África'),
    ('Sudán del Sur', 'África'),
    ('Suecia', 'Europa'),
    ('Suiza', 'Europa'),
    ('Surinam', 'América'),
    ('Tailandia', 'Asia'),
    ('Tanzania', 'África'),
    ('Tayikistán', 'Asia'),
    ('Timor Oriental', 'Asia'),
    ('Togo', 'África'),
    ('Tonga', 'Oceanía'),
    ('Trinidad y Tobago', 'América'),
    ('Túnez', 'África'),
    ('Turkmenistán', 'Asia'),
    ('Turquía', 'Asia'),
    ('Tuvalu', 'Oceanía'),
    ('Ucrania', 'Europa'),
    ('Uganda', 'África'),
    ('Uruguay', 'América'),
    ('Uzbekistán', 'Asia'),
    ('Vanuatu', 'Oceanía'),
    ('Vaticano', 'Europa'),
    ('Venezuela', 'América'),
    ('Vietnam', 'Asia'),
    ('Yemen', 'Asia'),
    ('Yibuti', 'África'),
    ('Zambia', 'África'),
    ('Zimbabue', 'África');
    """

    # Comercios españoles
    INSERT_COMERCIOS = """
    INSERT INTO COMERCIOS (COMERCIO, DIRECCION, COD_POSTAL, POBLACION, PROVINCIA, 
            ID_PAIS, OBSERVACIONES) 
    VALUES
    ('Kiwoko', 'Calle Serrano 45', '28001', 'Madrid', 'Madrid', 10058,
     'Cadena nacional con sección de acuariofilia dulce y marina'),
    ('Tiendanimal', 'Avenida de la Ilustración 51', '28029', 'Madrid', 'Madrid', 10058,
     'Gran superficie especializada en animales y acuariofilia'),
    ('Acuarios Amazonas', 'Carrer de Mallorca 410', '08013', 'Barcelona', 'Barcelona', 10058,
     'Especialistas en acuarios plantados y peces tropicales'),
    ('Nascapers', 'Carrer de Pujades 77', '08005', 'Valencia', 'Valencia', 10058,
     'Referencia en aquascaping y productos ADA'),
    ('Coral Reef Aquarium', 'Calle Juan XXIII 12', '29003', 'Málaga', 'Málaga', 10058,
     'Especialistas en acuario marino y arrecife'),
    ('Acuariofilia Madrid', 'Calle Alcalá 520', '28027', 'Madrid', 'Madrid', 10058,
     'Tienda tradicional con peces, plantas y equipamiento'),
    ('Reef Planet', 'Avenida de Andalucía 98', '41007', 'Sevilla', 'Sevilla', 10058,
     'Especialistas en arrecife y sistemas marinos'),
    ('Planeta Azul Acuarios', 'Calle San Vicente 132', '46007', 'Valencia', 'Valencia', 10058,
     'Acuarios, peces tropicales y asesoramiento técnico'),
    ('Tropiacuarium Bilbao', 'Calle Juan de Garay 25', '48012', 'Bilbao', 
    'Bizkaia', 10058,
     'Acuariofilia dulce y marina'),
    ('Acuarios Tropical', 'Calle Aragón 215', '50010', 'Zaragoza', 'Zaragoza', 10058,
     'Peces tropicales, plantas y material técnico');
    """

    # Inserta dificultad de plantas
    INSERT_DIFICULTAD_PLANTAS = """
    INSERT INTO DIFICULTADES_PLANTAS (NIVEL, DIFICULTAD_PLANTA, DESCRIPCION) VALUES
    (1, 'Muy fácil', 'Plantas extremadamente resistentes que toleran baja iluminación y no requieren CO2 ni fertilización estricta.'),
    (2, 'Fácil', 'Plantas poco exigentes que crecen bien con iluminación moderada y fertilización básica.'),
    (3, 'Media-fácil', 'Plantas con pocos requerimientos adicionales, aptas para aficionados con algo de experiencia.'),
    (4, 'Media', 'Plantas con requerimientos moderados de luz y nutrientes; el CO2 mejora su crecimiento.'),
    (5, 'Media-difícil', 'Plantas que requieren cierto control de parámetros, iluminación y fertilización.'),
    (6, 'Difícil', 'Plantas exigentes que requieren iluminación intensa, fertilización controlada y normalmente CO2.'),
    (7, 'Muy difícil', 'Plantas muy sensibles destinadas a acuarios avanzados con control preciso de luz, CO2 y nutrientes.');
    """

    # Inserta periodicidades
    INSERT_PERIODICIDADES = """
    INSERT INTO PERIODOS (PERIODO) VALUES
    ('Hora(s)'),
    ('Día(s)'),
    ('Semana(s)'),
    ('Mes(es)'),
    ('Año(s)'),
    ('Según necesidad'),
    ('Veces al día'),
    ('Veces a la semana'),
    ('Veces al mes'),
    ('Veces al año');
    """

    # Inserta los tipos de control de la temperatura
    INSERT_TIPO_CONTROL_TEMPERATURA = """
    INSERT INTO TIPOS_CONTROL_TEMPERATURA
    (TIPO_CONTROL_TEMPERATURA, DESCRIPCION)
    VALUES
    ('Calentador', 'Dispositivo destinado a aumentar y mantener la temperatura del agua.'),
    ('Enfriador', 'Dispositivo destinado a reducir la temperatura del agua del acuario.'),
    ('Ventilador', 'Sistema de ventilación para favorecer la evaporación y disminuir la temperatura.'),
    ('Controlador térmico', 'Dispositivo electrónico que regula automáticamente sistemas de calefacción y refrigeración.'),
    ('Termómetro', 'Dispositivo utilizado para medir y monitorizar la temperatura del agua.');
    """

    # Inserta las unidades de temperatura
    INSERT_UNIDADES_TEMPERATURA = """
    INSERT INTO UNIDADES_TEMPERATURA
    (UNIDAD_TEMPERATURA, SIMBOLO, DESCRIPCION)
    VALUES
    ('Grado Celsius', '°C', 'Unidad de temperatura utilizada habitualmente en acuariofilia.'),
    ('Grado Fahrenheit', '°F', 'Unidad de temperatura utilizada principalmente en países anglosajones.'),
    ('Kelvin', 'K', 'Unidad absoluta de temperatura utilizada en ámbitos científicos.');
    """

    # Inserta las unidades de potencia
    INSERT_UNIDADES_POTENCIA = """
    INSERT INTO UNIDADES_POTENCIA
    (UNIDAD_POTENCIA, SIMBOLO, DESCRIPCION)
    VALUES
    ('Vatio', 'W', 'Unidad de potencia eléctrica utilizada habitualmente en dispositivos de acuariofilia.'),
    ('Kilovatio', 'kW', 'Unidad de potencia equivalente a 1000 vatios.'),
    ('Caballo de potencia', 'HP', 'Unidad utilizada ocasionalmente en enfriadores y bombas de gran potencia.'); 
    """

    # Insertamos las unidades de distancia
    INSERT_UNIDADES_DISTANCIA = """
    INSERT INTO UNIDADES_DISTANCIA (UNIDAD_DISTANCIA, SIMBOLO, DESCRIPCION)
    VALUES  
    ('Milímetro', 'mm', 'Unidad métrica equivalente a una milésima de metro.'),
    ('Centímetro', 'cm', 'Unidad métrica equivalente a una centésima de metro.'),
    ('Metro', 'm', 'Unidad básica de longitud del Sistema Internacional.'),
    ('Pulgada', 'in', 'Unidad anglosajona equivalente a 25,4 milímetros.'),
    ('Pie', 'ft', 'Unidad anglosajona equivalente a 12 pulgadas o 30, 
    48 centímetros.');
    """

    # Unidades de energía
    INSERT_UNIDADES_ENERGIA = """
    INSERT INTO UNIDADES_ENERGIA (UNIDAD_ENERGIA, SIMBOLO, DESCRIPCION) VALUES
    ('Julio', 'J', 'Unidad de energía del Sistema Internacional.'),
    ('Kilojulio', 'kJ', 'Unidad de energía equivalente a mil julios.'),
    ('Vatio-hora', 'Wh', 'Energía consumida por un dispositivo de un vatio durante una hora.'),
    ('Kilovatio-hora', 'kWh', 'Unidad de energía equivalente a mil vatios-hora. Habitual en facturación eléctrica.'),
    ('Caloría', 'cal', 'Unidad de energía equivalente aproximadamente a 4,184 julios.'),
    ('Kilocaloría', 'kcal', 'Unidad de energía equivalente a mil calorías.'),
    ('Kilovatio-segundo', 'kWs', 'Unidad de energía equivalente a mil julios.');
    """

    # Unidades de caudal
    INSERT_UNIDADES_CAUDAL = """
    INSERT INTO UNIDADES_CAUDAL (UNIDAD_CAUDAL, SIMBOLO, DESCRIPCION) VALUES
    ('Litro por hora', 'L/h', 'Caudal equivalente al desplazamiento de un litro de fluido por hora.'),
    ('Litro por minuto', 'L/min', 'Caudal equivalente al desplazamiento de un litro de fluido por minuto.'),
    ('Litro por segundo', 'L/s', 'Caudal equivalente al desplazamiento de un litro de fluido por segundo.'),
    ('Metro cúbico por hora', 'm³/h', 'Caudal equivalente al desplazamiento de un metro cúbico de fluido por hora.'),
    ('Metro cúbico por segundo', 'm³/s', 'Caudal equivalente al desplazamiento de un metro cúbico de fluido por segundo.'),
    ('Mililitro por minuto', 'ml/min', 'Caudal equivalente al desplazamiento de un mililitro de fluido por minuto.'),
    ('Galón estadounidense por hora', 'US gal/h', 'Caudal equivalente al desplazamiento de un galón estadounidense por hora.'),
    ('Galón estadounidense por minuto', 'US gal/min', 'Caudal equivalente al desplazamiento de un galón estadounidense por minuto.'),
    ('Galón imperial por hora', 'Imp gal/h', 'Caudal equivalente al desplazamiento de un galón imperial por hora.'),
    ('Galón imperial por minuto', 'Imp gal/min', 'Caudal equivalente al desplazamiento de un galón imperial por minuto.');
    """

    # Unidades de presión
    INSERT_UNIDADES_PRESION = """
    INSERT INTO UNIDADES_PRESION (UNIDAD_PRESION, SIMBOLO, DESCRIPCION) VALUES
    ('Pascal', 'Pa', 'Unidad de presión del Sistema Internacional.'),
    ('Kilopascal', 'kPa', 'Unidad de presión equivalente a mil pascales.'),
    ('Megapascal', 'MPa', 'Unidad de presión equivalente a un millón de pascales.'),
    ('Bar', 'bar', 'Unidad de presión equivalente a 100 000 pascales.'),
    ('Milibar', 'mbar', 'Unidad de presión equivalente a una milésima de bar.'),
    ('Atmósfera', 'atm', 'Unidad de presión equivalente a 101 325 pascales.'),
    ('Milímetro de mercurio', 'mmHg', 'Unidad de presión equivalente a la presión ejercida por una columna de mercurio de un milímetro.'),
    ('Libra por pulgada cuadrada', 'psi', 'Unidad de presión anglosajona equivalente aproximadamente a 6 894,76 pascales.'),
    ('Metro de columna de agua', 'mH₂O', 'Unidad de presión equivalente a la presión ejercida por una columna de agua de un metro.'),
    ('Centímetro de columna de agua', 'cmH₂O', 'Unidad de presión equivalente a la presión ejercida por una columna de agua de un centímetro.');
    """

    # Iluminación
    INSERT_UNIDADES_IULUMINACION = """
    INSERT INTO UNIDADES_ILUMINACION (UNIDAD_ILUMINACION, SIMBOLO, DESCRIPCION) VALUES
    ('Lumen', 'lm', 'Unidad de flujo luminoso emitido por una fuente de luz.'),
    ('Lux', 'lx', 'Unidad de iluminancia equivalente a un lumen por metro cuadrado.'),
    ('Candela', 'cd', 'Unidad de intensidad luminosa del Sistema Internacional.'),
    ('Vatio por metro cuadrado', 'W/m²', 'Densidad de potencia luminosa incidente sobre una superficie.'),
    ('Micromol por metro cuadrado y segundo', 'µmol/m²/s', 'Unidad de densidad de flujo de fotones fotosintéticos (PPFD), utilizada para evaluar la luz disponible para las plantas.'),
    ('Mol por metro cuadrado y día', 'mol/m²/día', 'Unidad de integral diaria de luz (DLI), que expresa la cantidad de fotones fotosintéticos recibidos durante un día.'),
    ('Kelvin', 'K', 'Unidad de temperatura de color correlacionada de una fuente luminosa.'),
    ('Nanómetro', 'nm', 'Unidad utilizada para expresar la longitud de onda de la luz.');
    """

    # kH
    INSERT_UNIDADES_KH = """
    INSERT INTO UNIDADES_KH (UNIDAD_KH, SIMBOLO, DESCRIPCION) VALUES
    ('Grado alemán de dureza de carbonatos', '°dKH', 'Unidad habitual en acuariofilia. 1 °dKH equivale a 17,848 mg/L de CaCO3.'),
    ('Miligramos por litro de CaCO3', 'mg/L CaCO3', 'Unidad de concentración equivalente de carbonato cálcico.'),
    ('Partes por millón de CaCO3', 'ppm CaCO3', 'Unidad equivalente aproximadamente a mg/L de CaCO3 en agua.'),
    ('Miliequivalentes por litro', 'meq/L', 'Unidad de concentración equivalente. 1 °dKH equivale aproximadamente a 0,357 meq/L.'),
    ('Milimoles por litro de CaCO3', 'mmol/L CaCO3', 'Unidad molar equivalente. 1 °dKH equivale aproximadamente a 0,1783 mmol/L de CaCO3.');
    """

    # GH
    INSERT_UNIDADES_GH = """
    INSERT INTO UNIDADES_GH (UNIDAD, SIMBOLO, DESCRIPCION) VALUES
    ('Grado alemán', '°dGH', 'Grado de dureza alemán. 1 °dGH = 17,848 mg/L CaCO3.'),
    ('Grado francés', '°fH', 'Grado de dureza francés. 1 °fH = 10 mg/L CaCO3.'),
    ('Grado inglés', '°eH', 'Grado de dureza inglés o Clark. 1 °eH ≈ 14,254 mg/L CaCO3.'),
    ('Granos por galón', 'gpg', 'Grains per gallon. 1 gpg ≈ 17,118 mg/L CaCO3.'),
    ('Miligramos por litro', 'mg/L', 'Concentración equivalente de CaCO3.'),
    ('Partes por millón', 'ppm', 'En agua diluida equivale aproximadamente a mg/L.'),
    ('Milimoles por litro', 'mmol/L', '1 mmol/L = 100,09 mg/L CaCO3.'),
    ('Miliequivalentes por litro', 'mEq/L', '1 mEq/L = 50,04 mg/L CaCO3.');
    """

    # Conductividad
    INSERT_UNIDADES_CONDUCTIVIDAD = """
    INSERT INTO UNIDADES_CONDUCTIVIDAD (UNIDAD, SIMBOLO, DESCRIPCION) VALUES
    ('Microsiemens por centímetro', 'µS/cm', 'Unidad habitual para medir la conductividad del agua en acuariofilia.'),
    ('Milisiemens por centímetro', 'mS/cm', 'Unidad de conductividad eléctrica. 1 mS/cm = 1000 µS/cm.'),
    ('Siemens por metro', 'S/m', 'Unidad del Sistema Internacional. 1 S/m = 10000 µS/cm.'),
    ('Milisiemens por metro', 'mS/m', 'Unidad de conductividad eléctrica. 1 mS/m = 10 µS/cm.'),
    ('Microsiemens por metro', 'µS/m', 'Unidad de conductividad eléctrica. 1 µS/m = 0,01 µS/cm.');
    """

    # Salinidad
    INSERT_UNIDADES_SALINIDAD = """
    INSERT INTO UNIDADES_SALINIDAD (UNIDAD, SIMBOLO, DESCRIPCION) VALUES
    ('Partes por mil', 'ppt', 'Partes de sal por cada mil partes de solución. Unidad habitual en acuariofilia marina.'),
    ('Gramos por kilogramo', 'g/kg', 'Masa de sales disueltas por kilogramo de agua de mar.'),
    ('Partes por millón', 'ppm', 'Partes de sal por millón de partes de solución.'),
    ('Porcentaje', '%', 'Proporción de sal expresada en porcentaje.'),
    ('Practical Salinity Unit', 'PSU', 'Escala práctica de salinidad basada en la relación de conductividad. Es adimensional.'),
    ('Gramos por litro', 'g/L', 'Concentración de sales disueltas expresada en gramos por litro de solución.');
    """

    # Densidad del agua
    INSERT_UNIDADES_DENSIDAD = """
    INSERT INTO UNIDADES_DENSIDAD (UNIDAD, SIMBOLO, DESCRIPCION) VALUES
    ('Kilogramos por metro cúbico', 'kg/m³', 'Unidad del Sistema Internacional para expresar la densidad.'),
    ('Gramos por centímetro cúbico', 'g/cm³', 'Unidad habitual en mediciones de densidad de líquidos.'),
    ('Gramos por mililitro', 'g/mL', 'Masa en gramos por mililitro de solución.'),
    ('Kilogramos por litro', 'kg/L', 'Masa en kilogramos por litro de solución.'),
    ('Gravedad específica', 'SG', 'Relación entre la densidad de la muestra y la densidad del agua de referencia. Adimensional.');
    """
    # Volumen
    INSERT_UNIDADES_VOLUMEN = """
    INSERT INTO UNIDADES_VOLUMEN (UNIDAD, SIMBOLO, DESCRIPCION) VALUES
    ('Microlitro', 'µL', 'Unidad de volumen equivalente a una millonésima de litro.'),
    ('Mililitro', 'mL', 'Unidad de volumen equivalente a una milésima de litro.'),
    ('Centilitro', 'cL', 'Unidad de volumen equivalente a una centésima de litro.'),
    ('Decilitro', 'dL', 'Unidad de volumen equivalente a una décima de litro.'),
    ('Litro', 'L', 'Unidad habitual para expresar la capacidad de los acuarios y recipientes.'),
    ('Decalitro', 'daL', 'Unidad de volumen equivalente a diez litros.'),
    ('Hectolitro', 'hL', 'Unidad de volumen equivalente a cien litros.'),
    ('Metro cúbico', 'm³', 'Unidad del Sistema Internacional. Equivale a 1000 litros.'),
    ('Pulgada cúbica', 'in³', 'Unidad imperial de volumen. 1 in³ ≈ 16,387 mL.'),
    ('Pie cúbico', 'ft³', 'Unidad imperial de volumen. 1 ft³ ≈ 28,3168 litros.'),
    ('Galón estadounidense', 'gal US', 'Unidad de volumen estadounidense. 1 gal US ≈ 3,7854 litros.'),
    ('Galón imperial', 'gal UK', 'Unidad de volumen británica. 1 gal UK ≈ 4,5461 litros.');
    """

    # Masa
    INSERT_UNIDADES_MASA = """
    INSERT INTO UNIDADES_MASA (UNIDAD, SIMBOLO, DESCRIPCION) VALUES
    ('Microgramo', 'µg', 'Unidad de masa equivalente a una millonésima de gramo.'),
    ('Miligramo', 'mg', 'Unidad de masa equivalente a una milésima de gramo.'),
    ('Gramo', 'g', 'Unidad básica de masa utilizada habitualmente en acuariofilia.'),
    ('Kilogramo', 'kg', 'Unidad de masa equivalente a mil gramos.'),
    ('Tonelada', 't', 'Unidad de masa equivalente a mil kilogramos.'),
    ('Onza', 'oz', 'Unidad de masa del sistema anglosajón. Equivale aproximadamente a 28,35 gramos.'),
    ('Libra', 'lb', 'Unidad de masa del sistema anglosajón. Equivale aproximadamente a 453,59 gramos.');
    """

    # Concentración
    INSERT_UNIDADES_CONCENTRACION = """
    INSERT INTO UNIDADES_CONCENTRACION (UNIDAD, SIMBOLO, DESCRIPCION) VALUES
    ('Microgramo por litro', 'µg/L', 'Concentración equivalente a un microgramo de sustancia por litro de agua.'),
    ('Miligramo por litro', 'mg/L', 'Concentración equivalente a un miligramo de sustancia por litro de agua.'),
    ('Gramo por litro', 'g/L', 'Concentración equivalente a un gramo de sustancia por litro de agua.'),
    ('Microgramo por mililitro', 'µg/mL', 'Concentración equivalente a un microgramo de sustancia por mililitro.'),
    ('Miligramo por mililitro', 'mg/mL', 'Concentración equivalente a un miligramo de sustancia por mililitro.'),
    ('Gramo por mililitro', 'g/mL', 'Concentración equivalente a un gramo de sustancia por mililitro.'),
    ('Partes por millón', 'ppm', 'Unidad de concentración equivalente aproximadamente a mg/L en agua diluida.'),
    ('Partes por billón', 'ppb', 'Unidad de concentración equivalente aproximadamente a µg/L en agua diluida.'),
    ('Porcentaje', '%', 'Concentración expresada como proporción porcentual.'),
    ('Milimol por litro', 'mmol/L', 'Concentración de cantidad de sustancia expresada en milimoles por litro.'),
    ('Micromol por litro', 'µmol/L', 'Concentración de cantidad de sustancia expresada en micromoles por litro.'),
    ('Miliequivalente por litro', 'mEq/L', 'Concentración de equivalentes químicos por litro de disolución.');
    """
