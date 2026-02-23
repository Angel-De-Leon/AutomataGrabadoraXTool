import pygetwindow as gw # type: ignore
import pyautogui as pg # type: ignore
import pyperclip as cl # type: ignore
import requests # type: ignore
import time
import os
import sys
import json
# from screeninfo import get_monitors # type: ignore


#---------------------------------------------------------------------------------------------
# INICIA ZONA DE FUNCIONES
#---------------------------------------------------------------------------------------------
#Buscamos Imagen
def pBuscarImagen(sNombreImagen,xConfianza,nIntentos,nRetardo,xCambioConfianza=0.00):

    if not os.path.exists(sNombreImagen):
        print(f"El archivo {sNombreImagen} no existe.")
        pg.alert(text=f'No fue posible encontrar el archivo {sNombreImagen}, por favor, vuelva a cargar la ventana.', title='Proceso cancelado', button='OK')
        sys.exit()

    x = 0
    y = 0
    intentos = 0
    while x == 0  and y == 0 and intentos < nIntentos:
        print("Obteniendo Coordenadas de "+sNombreImagen+", Confianza = "+str(xConfianza)+"... Intento "+str(intentos + 1))
        try:
            x, y = pg.locateCenterOnScreen(sNombreImagen, confidence = xConfianza)
        except:
            x = 0
            y = 0
            intentos = intentos + 1
            xConfianza = xConfianza + xCambioConfianza
            time.sleep(nRetardo)
    return x,y

def pObtenerCoordenadasImagen(sNombreImagen,xConfianza,nIntentos,nRetardo,xCambioConfianza=0.00):
    x           = 0
    y           = 0
    ancho       = 0
    alto        = 0
    intentos    = 0
    while ancho == 0  and alto == 0 and intentos < nIntentos:
        print("Obteniendo Coordenadas de "+sNombreImagen+", Confianza = "+str(xConfianza)+"... Intento "+str(intentos + 1))
        try:
            x, y, ancho, alto = pg.locateOnScreen(sNombreImagen, confidence = xConfianza)
        except:
            x       = 0
            y       = 0
            ancho   = 0
            alto    = 0
            intentos = intentos + 1
            xConfianza = xConfianza + xCambioConfianza
            time.sleep(nRetardo)
    return x,y,ancho,alto

def pCerrar():
    xTool = pg.getWindowsWithTitle("xTool")
    if xTool:
        xTool.activate()
        print("Cerrando...")
        pg.hotkey("ctrl","w")
        pg.press('tab')
        pg.press('enter')
        time.sleep(2)

def pCerrarPestana(sRuta):
    xTool = pg.getWindowsWithTitle("xTool")[0]
    if xTool:
        xTool.activate()
        time.sleep(1.5)
        #Busca boton para cerrar el programa
        pg.hotkey("ctrl","w")
        time.sleep(1.5)
        #Busca boton para no guardar el proyecto
        x, y = pBuscarImagen(sRuta+'DontSave.PNG', 0.80, 5, 1, -0.01)
        if x != 0  and y != 0:
            pg.click(x,y)
            time.sleep(1.5)
        else:
            print("No fue posible encontrar la imagen para No guardar el documento")
            # pg.alert(text='No fue posible cerrar la pestaña del proyecto, por favor, cierre manualmente sin guardar los cambios.', title='Proceso cancelado', button='OK')
            # return
        
#---------------------------------------------------------------------------------------------
# TERMINA ZONA DE FUNCIONES
#---------------------------------------------------------------------------------------------

def main():

#Obtenemos parámetros
    # Acciones: 1 - Calibrar / 2 - Grabar
    try:
        sParams                 = sys.argv
        jParametros             = sParams[1] if len(sParams) > 1 else "{\"API\":\"http://69.197.178.164:677/Sales/LaserAutoFocus\", \
                                                                        \"UserID\":\"1\", \
                                                                        \"Environment\":\"777\", \
                                                                        \"Font\":\"Monotype Corsiva\", \
                                                                        \"FontSize\":\"11\", \
                                                                        \"Accion\":\"2\", \
                                                                        \"Value\":\"4.99\", \
                                                                        \"Power\":\"90\", \
                                                                        \"Speed\":\"100\", \
                                                                        \"Pass\":\"2\", \
                                                                        \"Lines\":\"200\"}"
        jParametros             = json.loads(jParametros)
    
        sEnvironment            = str(jParametros["Environment"])
        slaserAutoFocusUserID   = str(jParametros["UserID"])
        sURL                    = jParametros["API"]
        sValue                  = jParametros["Value"]
        sPower                  = jParametros.get("Power", "90") #["Power"] if sPower != "" else 90 
        sSpeed                  = jParametros.get("Speed","100") #["Speed"] if sSpeed != "" else 100
        sPass                   = jParametros.get("Pass", "2") #["Pass"] if sPass != "" else 2
        Lines                   = jParametros.get("Lines", "200") #["Lines"] if sLines != "" else 200

        sAccion                 = jParametros["Accion"]
        #sRuta                  = jParaC:/NESGoTest/Apps/GrabadoLaser/
        # TestFile.xcs
        #   metros["Ruta"]

        sFuente                 = jParametros["Font"]
        xTamFuente              = jParametros["FontSize"]
        xLineas                 = int(jParametros["Lines"])
        xTaps: int              = 0

        if xLineas > 200:
           xTaps = int((xLineas-200)/20)
        if xLineas < 200:    
            xTaps = int((200-xLineas)/20)


    except KeyError as e:
        print(f"Falta la clave {e} en los parámetros de entrada.")
        pg.alert(text=f"Falta la clave {e} en los parámetros de entrada al ejecutar el programa, verifique.", title='Error', button='OK')
        return

    except ValueError:
        print("Error al capturar los parametros de entrada")
        pg.alert(text="Error al capturar los parametros de entrada al ejecutar el programa, verifique.", title='Error', button='OK')
        return
    
    sNombrePrograma         = "xTool Creative Space.exe"
    sMensajeApi             = ""

    #Se ajusta la direccion de la ruta segun el ambiente recibido
    if sEnvironment == "1":
        sRuta = "C:/NESGo/Apps/GrabadoLaser/"
    else:
        sRuta = "C:/NESGoTest/Apps/GrabadoLaser/"

    #Se ejecuta el codigo correspondiente a la accion ingresada
    if (sAccion == "1"): #Calibrar
        print("Accion: Calibrar")
        pg.alert(text="Iniciando versión 1.33", timeout=1000)
        tasklist = os.popen('tasklist').read()
        if not sNombrePrograma.lower() in tasklist.lower(): #Valida si se está ejecutando xTool
            try:
                os.system('start "" "C:/Program Files/Makeblock/xTool Creative Space/xTool Creative Space.exe"')
            except ValueError:
                pg.alert(text="No se encontró la ruta de la aplicación", title='Error', button='OK')
                return  #Se detiene el programa chsm jaja
            time.sleep(12)   #Esperar a que se abra el xTool

        xtool_window = gw.getWindowsWithTitle('xTool Creative Space')[0]
        nesgo_window = gw.getWindowsWithTitle('NICE')[0]

        if xtool_window.isMinimized: #Valida si la ventana esta minimizada
            xtool_window.restore()
        xtool_window.activate()

        #Busca boton de cerrar ventana de actualizacion
        x, y = pBuscarImagen(sRuta+'CloseUpdateWindow.PNG', xConfianza=0.80, nIntentos=5, nRetardo=1)
        if x != 0  and y != 0:
            pg.click(x,y)
            time.sleep(1.5)

        #Buscar boton de NewProject
        x, y = pBuscarImagen(sRuta+'NewProject.PNG', xConfianza=0.80, nIntentos=15, nRetardo=1, xCambioConfianza=-0.0075)
        if x != 0  and y != 0:
            pg.click(x,y)
            time.sleep(12.5)
            #Buscar imagen de Canva
            x, y = pBuscarImagen(sRuta+"Canvas1.PNG", xConfianza=0.80, nIntentos=20, nRetardo=1)
            if x == 0  and y == 0:
                print("No fue posible abrir la plantilla")
                pg.alert(text='No fue posible abrir el archivo, por favor, vuelva a iniciar el proceso de calibración.', title='Proceso cancelado', button='OK')
                pCerrarPestana(sRuta)
                return
            #Busca boton para iniciar calibracion
            pg.move(50,50)
            xI, yI = pBuscarImagen(sRuta+'InitButton.PNG', xConfianza=0.80, nIntentos=20, nRetardo=1)
            if xI != 0  and yI != 0:
                time.sleep(4)
                pg.click(xI,yI)
                time.sleep(1.5)
                #Busca boton para confirmar calibracion
                x, y = pBuscarImagen(sRuta+'OkButton.PNG', xConfianza=0.90, nIntentos=10, nRetardo=1, xCambioConfianza=-0.01)
                if x != 0  and y != 0:
                    pg.click(x,y)
                    time.sleep(15)
                    #Se escribe el tamanio
                    pg.click(xI,yI)
                    pg.write(sValue)
                    pg.press("enter")
                    time.sleep(5)
                    #Se termina el proceso, se cierra pestana
                    pCerrarPestana(sRuta)
                    
                    #Se llama a la API
                    headers = {
                        'Content-Type': 'application/json',
                        'Authorization': 'BASIC TkVTOlBydWViYXM=',
                        'Environment': sEnvironment,
                        'UserID': slaserAutoFocusUserID
                    }
                    # Datos que se enviarán en el cuerpo de la solicitud POST.
                    payload = {
                        'LaserAutoFocusUserID': int(slaserAutoFocusUserID),
                    }
                    # Realizar el POST request.
                    response = requests.post(sURL, json=payload, headers=headers)

                    # Comprobar la respuesta de la solicitud.
                    if response.status_code == 200:
                        print('Solicitud exitosa!')
                        print('Respuesta del servidor:', response.json())
                        # sMensajeApi = 'Registro guardado con éxto'
                    else:
                        print('Falló la solicitud, código de estado:', response.status_code)
                        print('Contenido de la respuesta:', response.text)
                        sMensajeApi = ' No se pudo guardar el registro, verifique'

                    if nesgo_window.isMinimized: #Valida si la ventana esta minimizada
                        nesgo_window.restore()
                    nesgo_window.activate()
                    pg.alert(text="Calibración completa. "+sMensajeApi, title='Proceso completado', button='OK')

                else:
                    pCerrarPestana(sRuta)
                    print("No fue posible encontrar la imagen de confirmacion para iniciar la calibracion")
                    pg.alert(text='No fue posible iniciar el proceso de calibración, por favor, vuelva a iniciar el proceso.', title='Proceso cancelado', button='OK')
            else:
                print("No fue posible encontrar la imagen de Init para iniciar la calibracion")
                pCerrarPestana(sRuta)
                if nesgo_window.isMinimized: #Valida si la ventana esta minimizada
                    nesgo_window.restore()
                nesgo_window.activate()
                pg.alert(text="No es necesario volver a calibrar el equipo.", title='Proceso completado', button='OK')
        else:
            print("No fue posible encontrar la imagen de Nuevo Proyecto para iniciar la calibracion")
            pg.alert(text="No pudo completarse la calibración.", title='Proceso cancelado', button='OK')

        print('Proceso terminado')


    else: # Grabar
        print("Accion: Grabar")
        #Libera el control manual de autogui
        pg.FAILSAFE = True 

        #Verificamos que xTool esté abierto
        nTries  = 0
        xtool_window   = []
        while not xtool_window and nTries < 5:
            xtool_window = pg.getWindowsWithTitle("xTool")[0]
            print("Esperamos a xtool")
            time.sleep(2)
            nTries = nTries + 1

        if not xtool_window:
            print("xTool no se encuentra abierto, verifique")
            pg.alert(text='xTool no se encuentra abierto, verifique', title='Proceso cancelado', button='OK')
            return
        
        if xtool_window.isMinimized: #Valida si la ventana esta minimizada
            xtool_window.restore()        
        xtool_window.activate()
        
        #Maximizamos xTool si no está maximizado
        if not xtool_window.isMaximized:
            xtool_window.maximize()

        #Obteniendo resolución del monitor
        # for monitor in get_monitors():
        #     width = monitor.width
        #     height = monitor.height
        print("Inicializando bot para ejecución de proceso de grabado laser...")

        #Abrimos archivo de grabado
        pg.alert(text="Iniciando versión 1.33", timeout=1000)
        x, y = pBuscarImagen(sRuta+'OpenFromComputer.png', xConfianza=0.55, nIntentos=15, nRetardo=1, xCambioConfianza=-0.01)
        if x == 0  and y == 0:
            print("No fue posible encontrar la imagen")
            pg.alert(text='No fue posible abrir el archivo (openfile)', title='Proceso cancelado', button='OK')
            pCerrar()
            return
        else:
            pg.click(x, y)
            time.sleep(1)
            pg.hotkey("alt","D")    #Escribir la ruta en el explorador de archivos
            time.sleep(0.5)
            pg.typewrite(sRuta)
            time.sleep(0.3)
            pg.press('enter')
            time.sleep(1)
            pg.hotkey("alt","A")
            pg.hotkey("alt","N")
            time.sleep(0.5)
            pg.typewrite('TestFile.xcs')
            time.sleep(0.5)
            pg.press('enter')
            time.sleep(6)

        #Validamos archivo y resolución
        # sRutaEjemplo = sRuta+'Ejemplo'+str(width)+'x'+str(height)+'.png'
        # if not os.path.isfile(sRutaEjemplo):
        #     sRutaEjemplo = sRuta+'Ejemplo1920x1080.png'

        #Seleccionamos texto
        # x, y = pBuscarImagen(sRutaEjemplo, xConfianza=0.60, nIntentos=10, nRetardo=1, xCambioConfianza=-0.01)
        # if x == 0  and y == 0:
        #     print("No fue posible encontrar la imagen")
        #     pg.alert(text='No fue posible cambiar el texto, por favor, vuelva a iniciar el proceso (text)', title='Proceso cancelado', button='OK')
        #     pCerrarPestana(sRuta)
        #     return

        # pg.click(x, y)
        # time.sleep(3)
        # pg.doubleClick(x, y, 0.3)
        # time.sleep(2)
        # pg.hotkey("ctrl","a")

        x, y = pBuscarImagen(sRuta+"Canvas1.PNG", xConfianza=0.80, nIntentos=20, nRetardo=1)
        if x == 0  and y == 0:
            print("No fue posible abrir la plantilla")
            pg.alert(text='No fue posible abrir el archivo, por favor, vuelva a iniciar el proceso (text)', title='Proceso cancelado', button='OK')
            pCerrarPestana(sRuta)
            return
        #Escribimos texto (el texto viene en el portapapeles)
        time.sleep(3)
        pg.hotkey("ctrl", "v")
        time.sleep(1.5)

        #Poner el texto rellenito asi gordito
        x, y = pBuscarImagen(sRuta+"Engrave.PNG", xConfianza=0.75, nIntentos=10, nRetardo=1)
        if x == 0  and y == 0:
            print("No fue posible encontrar la imagen Engrave.png para cambiar el formato del texto")
            pg.alert(text='No fue posible cambiar el formato de la fuente, por favor, vuelva a iniciar el proceso (font)', title='Proceso cancelado', button='OK')
            pCerrarPestana(sRuta)
            return
        pg.click(x,y)
        time.sleep(1)
        #Ir a la configuración de Power
        pg.press('tab', 4, 0.4)
        pg.typewrite(sPower, 0.4)
        pg.press('enter',1,0.4)
        #Ir a la configuración de Speed
        pg.press('tab', 2, 0.4)
        pg.typewrite(sSpeed, 0.4)
        pg.press('enter',1,0.3)
        #Ir a la configuración de Pass
        pg.press('tab', 1)
        pg.typewrite(sPass, 0.4)
        pg.press('enter')
        time.sleep(1)
        #Ir a la configuración de Lines per cm
        pg.press('tab', 1)
        time.sleep(0.5)
        pg.press('enter')
        if xLineas > 200: #Hacia abajo
            pg.press('down',xTaps,0.3)
        if xLineas < 200: #Hacia arriba
            pg.press('up',xTaps,0.3)
        pg.press('enter')
        time.sleep(1)

        #Cambiamos fuente y tamaño de fuente
        fuenteX, fuenteY, ancho, alto = pObtenerCoordenadasImagen(sRuta+'Fuente.png', xConfianza=0.70, nIntentos=7, nRetardo=0.5, xCambioConfianza=-0.05)
        if ancho == 0  and alto == 0:
            print("No fue posible encontrar la imagen")
            pg.alert(text='No fue posible cambiar la fuente, por favor, vuelva a iniciar el proceso (font)', title='Proceso cancelado', button='OK')
            pCerrarPestana(sRuta)
            return

        #Damos click en fuentes
        pg.click(fuenteX,fuenteY)
        pg.press('tab', 1, 0.3)
        pg.press('tab', 1, 0.3)
        pg.typewrite(sFuente)
        time.sleep(0.5)
        pg.press('down', 1, 0.3)
        pg.press('enter', 1, 0.3)
        time.sleep(0.3)

        #Damos click en tamaño de fuente
        x, y = pBuscarImagen(sRuta+"Regular.PNG", xConfianza=0.80, nIntentos=10, nRetardo=1)
        if x == 0  and y == 0:
            print("No fue posible encontrar la imagen Regular.png para cambiar el tamaño de la fuente")
            pg.alert(text='No fue posible cambiar el tamaño de la fuente, por favor, vuelva a iniciar el proceso (font)', title='Proceso cancelado', button='OK')
            pCerrarPestana(sRuta)
            return
        pg.moveTo(x, y, 0.5)
        time.sleep(0.6)
        pg.click(x,y)
        time.sleep(1)
        pg.press("tab")
        time.sleep(1)
        pg.typewrite(xTamFuente)
        time.sleep(1)
        pg.press('enter')
        time.sleep(1.5)
        #Alineamos
        # pg.click(x-60,y-50)
        pg.hotkey("ctrl","alt","shift","m") # Alterniativa ctrl+M y ctrl+E

        #Damos click en procesar
        x, y = pBuscarImagen(sRuta+'Procesar.png', xConfianza=0.70, nIntentos=10, nRetardo=0.5, xCambioConfianza=-0.03)
        if x == 0  and y == 0:
            print("No fue posible procesar el texto para su grabado")
            pg.alert(text='No fue posible procesar el texto para su grabado, por favor, vuelva a iniciar el proceso (process)', title='Proceso cancelado', button='OK')
            pCerrarPestana(sRuta)
            return
        pg.click(x, y)
        time.sleep(7)

        #Enviamos a grabar
        xs, ys = pBuscarImagen(sRuta+'Start.png', xConfianza=0.85, nIntentos=10, nRetardo=1, xCambioConfianza=-0.05)
        if xs == 0  and ys == 0:
            print("No fue posible iniciar el proceso de grabado")
            pg.alert(text='No fue posible iniciar el proceso de grabado, por favor, vuelva a iniciar el proceso (start)', title='Proceso cancelado', button='OK')
            pCerrarPestana(sRuta)
            return
        time.sleep(2.5)
        pg.click(xs, ys)
        time.sleep(4)

        #Verificamos READY
        x, y = pBuscarImagen(sRuta+'Listo.png', xConfianza=0.80, nIntentos=10, nRetardo=1, xCambioConfianza=-0.05)
        if x == 0 and y == 0:
            print("No fue posible detectar el termino de grabado (listo)")
            pg.alert(text='No fue posible detectar el termino del grabado, por favor cierre la ventana manualmente sin guardar los cambios (listo)', title='Proceso cancelado', button='OK')
            pCerrarPestana(sRuta)
            return 
    
        #Verificamos grabado terminado
        time.sleep(14)
        x, y = pBuscarImagen(sRuta+'Completo2.png', xConfianza=0.75, nIntentos=26, nRetardo=1, xCambioConfianza=-0.01)
        if x == 0 and y == 0:
            print("No fue posible detectar el termino de grabado (completo)")
            #Iniciamos proceso de cancelación
            print("clic en cancelar",xs,ys)
            pg.click(xs, ys)
            time.sleep(1)
            x, y = pBuscarImagen(sRuta+'ConfirmacionCancelar.png', xConfianza=0.80, nIntentos=15, nRetardo=1)
            if x == 0 and y == 0:
                pg.alert(text='No fue posible detectar el termino del grabado ni cancelar el proceso, por favor cierre la ventana manualmente sin guardar los cambios (completo-confirmación)', title='Proceso cancelado', button='OK')
                pCerrarPestana(sRuta)
                return
            else:
                #Retornamos y cerramos ventana
                pg.click(x, y)
                time.sleep(1)
                pg.click(xs, ys)
                time.sleep(1)
                pCerrarPestana(sRuta)
                xtool_window.minimize()
                pg.alert(text='No fue posible detectar el termino del grabado el proceso se canceló, por favor vuelva a intentarlo (completo)')
                return
        else: #Si se pudo grabar
            x, y = pBuscarImagen(sRuta+'RegresarCancelar.png', xConfianza=0.80, nIntentos=15, nRetardo=1)
            if x == 0 and y == 0:
                pg.alert(text="De click en el botón de OK y cierre la pestaña manualmente")
            else:
                pg.click(x, y)
                time.sleep(3)
                pg.hotkey("ctrl","w")
                pg.click(xs, ys)
                time.sleep(1)
                pCerrarPestana(sRuta)
                xtool_window.minimize()
                print("Proceso terminado con exito")

if __name__ == "__main__":
    main()
