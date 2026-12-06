from django.http import HttpResponse,HttpResponseNotFound
from django.utils.html import escape
from django.shortcuts import render
from django.shortcuts import redirect
from django.http import Http404
from bares import datos


def portada(request):
    contexto = {"bares": datos.listar_bares()}
    return render(request, "bares/portada.html", contexto)


def listado(request):
    contexto = {"bares": datos.listar_bares()}
    return render(request, "bares/listado.html", contexto)


def detalle(request, pk):
    bar = datos.obtener_bar(pk)
    if bar is None:
        #return HttpResponseNotFound("No hay ningún bar con ese identificador.")
        raise Http404("No hay ningún bar con ese identificador.")
    bares_por_barrio = datos.bares_por_barrio(bar["barrio"])
    contexto = { "bar": bar, "bares_por_barrio": bares_por_barrio}
    return render(request, "bares/detalle.html",contexto)

def inspector(request):
    return HttpResponse(
        f"method: {request.method}\n"
        f"path: {request.path}\n"
        f"GET: {request.GET}\n"
        f'ip: {request.META["REMOTE_ADDR"]}\n'
        f"host: {request.headers['Host']}",
        #Ejercicio 1 - HtppRequest y GET. La ip que aparece es la 127.0.0.1 y la de host la 127.0.0.1:8000 porque tanto el cliente como el servidor están en mi mismo equipo y a través del navegador actúa de cliente y, a través de Django con ip y el puerto, de servidor.
        content_type="text/plain; charset=utf-8",
        )

def buscar(request):
    termino = request.GET.get("q","").strip()
    barrio = request.GET.get("barrio","").strip()
    lista_barrios=datos.listar_barrios()
    resultado = datos.filtrar_bares(termino,barrio)
    contexto = {"resultados": resultado, "q": termino,"barrio": barrio ,"lista_barrios": lista_barrios}
    return render(request, "bares/buscar.html", contexto)

BARRIOS = ["La Viña", "El Pópulo", "Santa María"]

def validar_sugerencia(valores):
    """Devuelve la lista de errores de una sugerencia; vacía si es válida."""
    errores = []

    if valores["nombre"] == "":
        errores.append("Escribe el nombre del bar.")
    
    if datos.existe_bar(valores["nombre"]):
        errores.append("Ese bar ya está en la guía.")

    if valores["barrio"] not in BARRIOS:
        errores.append("Elige un barrio de la lista.")
    
    if len(valores["comentario"])>200:
        errores.append("Escribe un comentario de máximo 200 caracteres.")

    try:
        precio = int(valores["precio"])
    except ValueError:
        precio = None
    if precio is None or not 1 <= precio <= 100:
        errores.append("El precio medio debe ser un número entero entre 1 y 100.")

    return errores

def sugerir(request):
    valores = {"nombre": "", "barrio": "", "precio": "", "comentario": ""}
    errores = []
    resumen = None

    if request.method == "POST":
        valores["nombre"] = request.POST.get("nombre", "").strip()
        valores["barrio"] = request.POST.get("barrio", "").strip()
        valores["precio"] = request.POST.get("precio", "").strip()
        valores["comentario"] = request.POST.get("comentario", "").strip()

        errores = validar_sugerencia(valores)

        #éxito: no dibujamos nada en la vista sugerir, la mandamos a otra url.
        if not errores:
            # Éxito: no dibujamos nada aquí; mandamos a otra URL.
            return redirect("sugerencia_enviada")

    contexto = {
        "valores": valores,
        "errores": errores,
        "resumen": resumen,
        "barrios": BARRIOS,
    }
    return render(request, "bares/sugerir.html", contexto)

    # valores = request.GET.getlist("q")
    # termino = valores[0].strip() if valores else ""
    # if termino == "":
    #     return HttpResponse(
    #         "Escribe un término de búsqueda: /bares/buscar/?q=camarones"
    #     )
    # aviso = ""
    # if len(valores) > 1:
    #     aviso = "<p>El parámetro q llegó repetido; solo se atiende al primero.</p>"
    # return HttpResponse(f"{aviso}<p>Buscando «{escape(termino)}»...</p>".casefold())

def sugerencia_enviada(request):
    return render(request, "bares/sugerencia_enviada.html")

def portada_antigua(request):
    return redirect("portada", permanent=True)


# def portada(request):
#     #import ipdb; ipdb.set_trace()
#     total_barrios={}
#     for bar in BARES:
#         barrio = bar["barrio"]
#         if barrio in total_barrios:
#             total_barrios[barrio] = total_barrios[barrio] + 1
#         else:
#             total_barrios[barrio] = 1
#     contexto = {"bares": BARES, "total_barrios": total_barrios}
#     return render(request, "bares/portada.html",contexto )

# def acerca(request):
#     return HttpResponse(
#         "<h1>¿Qué es esta guía?</h1>"
#         "<p>Esta es una guía sobre los mejores bares de Cádiz.</p>"
#         "<p>La escribe Sergio Mateos con Django.</p>"
#     )
    
# def plato(request,pk):
#     for bar in BARES:
#         if bar["id"] == pk:
#             return HttpResponse(
#                 f"<h1>El plato estrella del bar {bar['nombre']}</h1>"
#             )
#     return HttpResponseNotFound("No hay ningún bar con ese identificador.")
# #Ejercicio 3 - HttpResponse y GET. La ruta captura 1 argumemto, pk. Dirección ya que está fija, no recibe ninguna variable con ese nombre como, por ejemplo, pk que sería un segmento capturado.