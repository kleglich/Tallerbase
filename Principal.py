from Formulario import Formulario
obj_formulario = Formulario()

aux_ventana = obj_formulario.iniciar_ventana()
obj_formulario.hacer_conexion()
obj_formulario.iniciar_preguntas()
aux_ventana.mainloop()

