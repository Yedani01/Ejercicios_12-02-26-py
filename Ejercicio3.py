
config_base = {
    "host": "localhost",
    "port": 3306,
    "debug": False
}

config_desarrollo = {
    "debug": True,
    "log_level": "verbose"
}

config_produccion = {
    "host": "192.168.1.10",
    "log_level": "error"
}

configuracion = {**config_base, **config_desarrollo}
config_prod = {**config_base, **config_produccion}

print("Configuracion en desarrollo:")
print(configuracion)

print("\nConfiguracion produccion:")
print(config_prod)



def conectar(host, port, debug, log_level="info"):
    print("\nConectando al sistema")
    print(f"Host: {host}")
    print(f"Puerto: {port}")
    print(f"Debug: {debug}")
    print(f"Nivel de log: {log_level}")

conectar(**configuracion)
conectar(**config_prod)


def conectar_dinamico(**wargs):
    print("\nConexion dinamica:")
    
    for clave in wargs:
        print(f"{clave}: {wargs[clave]}")


conectar_dinamico(**configuracion)
conectar_dinamico(**config_prod)