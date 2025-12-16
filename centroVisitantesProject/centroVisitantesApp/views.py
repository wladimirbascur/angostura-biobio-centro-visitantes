from django.shortcuts import render, get_object_or_404
from django.shortcuts import redirect
from django.urls import reverse
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Usuario, Area, Reserva
import secrets

# Simple in-memory data describing the museum areas.
# We keep data here to avoid adding models; it's enough for the static interactive site.
AREAS = [
	{
		'slug': 'fauna',
		'name': 'Fauna',
		'subtitle': 'Descubre la vida animal local',
		'description': 'Exhibiciones sobre la fauna de la región, con ejemplos, maquetas y audiovisuales.',
		'images': [
			{
				'src': 'centroVisitantesApp/img/churrindelsur.webp',
				'title': 'Churrín del Sur',
				'description': 'Pequeña y críptica ave que posee el rango de distribución más austral entre los rinocríptidos, con dos poblaciones que habitan distintos ambientes. Desde la Región del Biobío hasta Cabo de Hornos prefiere bosques templados y quebradas arbustivas. En su rango norte existe una población andina que habita hasta los 3.300 metros de altura entre las regiones de Coquimbo y Ñuble, y el borde adyacente de Argentina. Destaca por su resonante y repetitiva vocalización mientras se oculta con gran destreza entre la vegetación. Nidifica en grietas de rocas o en raíces de árboles, construyendo un nido de gran tamaño. Su plumaje es completamente negro apizarrado, aunque algunos adultos presentan una contrastada corona blanca. Los juveniles son mayormente parduzcos con un patrón algo barrado en el plumaje. Se alimenta de artrópodos, anélidos y eventualmente algunos frutos. Pese a que su población no se encuentra cuantificada, las grandes sequías de la zona central podrían causar algunos efectos adversos en la población de altura.'
			},
			{
				'src': 'centroVisitantesApp/img/huedhueddelsur.jpg',
				'title': 'Hued Hued del Sur',
				'description': 'Rinocríptido distintivo y de gran tamaño que vive en los bosques templados lluviosos de Chile y Argentina. Localmente se distribuye entre la Región del Biobío y el norte de la Región de Magallanes. Además de los bosques de Nothofagus, se encuentra también en bosques de quila y en plantaciones densas. Se caracteriza por su plumaje gris parduzco, con abdomen, rabadilla y corona de color rufo y anillo periocular amarillento. Posee grandes y robustas patas negruzcas, especializadas para sus hábitos terrestres. Generalmente se encuentra solitario o en pareja al ser bastante territorial, especialmente durante el periodo reproductivo, donde marca presencia con su característico canto, siendo más fácil escucharlo que observarlo. Nidifica en cavidades bajo raíces de árboles o en troncos viejos. Se alimenta de insectos, frutos y trufas que obtiene escarbando en la hojarasca del bosque.'
			},
            {
				'src': 'centroVisitantesApp/img/taguaComun.jpg',
				'title': 'Tagua Comun',
				'description': 'Rálido común y abundante con una amplia distribución desde el sureste de Brasil hasta el extremo sur de Chile y Argentina. Localmente se distribuye de forma regular desde Copiapó hasta Isla Navarino, con algunos registros hasta el norte de Antofagasta. Frecuenta humedales, tranques, desembocaduras y ocasionalmente la costa. Generalmente habita a bajas altitudes, pero puede encontrarse hasta los 4.000 msnm. Se distingue por su plumaje mayormente negruzco con subcaudales blancas, pico y escudete amarillo, separados por una franja rojiza. Fuera del agua se pueden apreciar sus enormes patas lobuladas de color oliváceo. Dependiendo de las condiciones ambientales, puede reproducirse durante todo el año. Construye un nido flotante o cerca del agua y en este periodo se vuelve muy territorial. Su alimentación es omnívora y comprende principalmente plantas macrófitas e invertebrados.'
			},
            
    
		],
	},
	{
		'slug': 'flora',
		'name': 'Flora',
		'subtitle': 'Plantas y ecosistemas',
		'description': 'Colecciones botánicas y jardines interpretativos que muestran la diversidad vegetal.',
		'images': [
		{
			'src':'centroVisitantesApp/img/flor-de-quillay.jpg',
			'title': 'Flor del Arbol Quillay',
			'description': 'El quillay (Quillaja saponaria), es un árbol ancestral de la zona central del país, destacando por la presencia de saponinas en su corteza. Este es un compuesto químico de gran interés para expertos en diversas áreas, con aplicaciones que abarcan desde la industria farmacéutica y alimentaria hasta la agricultura y el bienestar animal.'
			},
        {
            'src':'centroVisitantesApp/img/copihue-rojo.jpg',
            'title':'Copihue',
            'description':'El copihue es una planta trepadora endémica de Chile, que crece naturalmente enredándose en árboles y arbustos desde la V hasta la X Región, en suelos húmedos y ricos en materia orgánica. Sus pétalos y hojas son gruesas, en cambio, sus tallos delgados, son muy firmes y pueden alcanzar hasta 6 m. de largo siendo el copihue la flor nacional de nuestro pais'
		},                    
		],
	},
	{
		'slug': 'historia',
		'name': 'Historia',
		'subtitle': 'Raíces y patrimonio',
		'description': 'Recorrido por la historia local: pueblo, tradiciones y relatos del territorio.',
		'images': [
			'centroVisitantesApp/img/historia-1.svg',
			'centroVisitantesApp/img/historia-2.svg',
		],
	},
	{
		'slug': 'cultura',
		'name': 'Cultura',
		'subtitle': 'Ciencia aplicada y sostenibilidad',
		'description': 'Exhibiciones prácticas sobre energías limpias y proyectos locales de sostenibilidad.',
		'images': [
			'centroVisitantesApp/img/energias-1.svg',
			'centroVisitantesApp/img/energias-2.svg',
		],
	},
]


def index(request):
	"""Página principal: muestra el mapa interactivo y las áreas."""
	return render(request, 'centroVisitantesApp/index.html', {'areas': AREAS})


def area_detail(request, slug):
	"""Detalle de un área con galería simple."""
	area = get_object_or_404(AREAS, slug=slug) if False else None
	# get_object_or_404 doesn't work with plain lists; implement manual lookup
	area = next((a for a in AREAS if a['slug'] == slug), None)
	if not area:
		from django.http import Http404

		raise Http404('Área no encontrada')
	return render(request, 'centroVisitantesApp/area_detail.html', {'area': area})


def reservas(request):
	"""Página de reservas: formulario que guarda datos en la base de datos."""
	if request.method == 'POST':
		nombre = request.POST.get('nombre', '').strip()
		email = request.POST.get('email', '').strip()
		telefono = request.POST.get('telefono', '').strip()
		fecha = request.POST.get('fecha', '').strip()
		personas = request.POST.get('personas', '').strip()
		servicio = request.POST.get('servicio', '').strip()

		if not nombre or not email or not fecha or not personas:
			messages.error(request, 'Por favor completa todos los campos obligatorios.')
			return redirect(reverse('reservas'))

		try:
			# Crear o recuperar usuario
			user, created = User.objects.get_or_create(
				email=email,
				defaults={
					'username': email.split('@')[0] + secrets.token_hex(4),
					'first_name': nombre.split()[0] if nombre else '',
					'last_name': ' '.join(nombre.split()[1:]) if len(nombre.split()) > 1 else ''
				}
			)
			
			# Crear o recuperar perfil de usuario
			usuario, created = Usuario.objects.get_or_create(
				user=user,
				defaults={'telefono': telefono or 'No especificado'}
			)
			
			# Actualizar teléfono si se proporciona
			if telefono and usuario.telefono != telefono:
				usuario.telefono = telefono
				usuario.save()
			
			# Obtener o crear área por defecto (Tour Museo)
			area, created = Area.objects.get_or_create(
				nombre='Tour Museo Angostura',
				defaults={
					'descripcion': 'Recorrido guiado por el museo del centro de visitantes',
					'capacidad': 30,
					'activa': True
				}
			)
			
			# Generar código único de reserva
			codigo = f'RES-{secrets.token_hex(4).upper()}'
			
			# Crear reserva
			reserva = Reserva.objects.create(
				usuario=usuario,
				area=area,
				fecha=fecha,
				hora='10:00',  # Hora por defecto
				personas=int(personas),
				estado='pendiente',
				codigo=codigo
			)
			
			messages.success(request, f'¡Reserva confirmada! Tu código es: {codigo}. Te contactaremos a {email}')
			return redirect(reverse('reservas'))
			
		except Exception as e:
			messages.error(request, f'Error al procesar la reserva: {str(e)}')
			return redirect(reverse('reservas'))

	return render(request, 'centroVisitantesApp/reservas.html')


def ubicacion(request):
	"""Página de ubicación con mapa interactivo completo."""
	return render(request, 'centroVisitantesApp/ubicacion.html')
