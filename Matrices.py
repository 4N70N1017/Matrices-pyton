import numpy as np

def rot_x(x: float, y: float, z: float, theta: float) -> np.ndarray:
    """
    Descripcion:
    Rota un punto en el espacio 3D alrededor del eje X por un ángulo dado.

    Parameters:
    x (float): Coordenada x del punto.
    y (float): Coordenada y del punto.
    z (float): Coordenada z del punto.
    theta (float): Ángulo de rotación en radianes.

    Returns:
    np.ndarray: Vector rotado como array de tamaño 3.
    """
    p = np.array([x, y, z])
    R = np.array([
        [1, 0, 0],
        [0, np.cos(theta), -np.sin(theta)],
        [0, np.sin(theta), np.cos(theta)]
    ])
    return R @ p

def rot_y(x: float, y: float, z: float, theta: float) -> np.ndarray:
    """
    Descripcion:
    Rota un punto en el espacio 3D alrededor del eje Y por un ángulo dado.

    Parameters:
    x (float): Coordenada x del punto.
    y (float): Coordenada y del punto.
    z (float): Coordenada z del punto.
    theta (float): Ángulo de rotación en radianes.

    Returns:
    np.ndarray: Vector rotado como array de tamaño 3.
    """
    p = np.array([x, y, z])
    R = np.array([
        [np.cos(theta), 0, np.sin(theta)],
        [0, 1, 0],
        [-np.sin(theta), 0, np.cos(theta)]
    ])
    return R @ p

def rot_z(x: float, y: float, z: float, theta: float) -> np.ndarray:
    """
    Descripcion:
    Rota un punto en el espacio 3D alrededor del eje Z por un ángulo dado.

    Parameters:
    x (float): Coordenada x del punto.
    y (float): Coordenada y del punto.
    z (float): Coordenada z del punto.
    theta (float): Ángulo de rotación en radianes.

    Returns:
    np.ndarray: Vector rotado como array de tamaño 3.
    """
    p = np.array([x, y, z])
    R = np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta), np.cos(theta), 0],
        [0, 0, 1]
    ])
    return R @ p

def rotar(x: float, y: float, z: float, theta: float, eje: str) -> np.ndarray:
    """
    Descripcion:
    Rota un punto en el espacio 3D alrededor del eje especificado ('x', 'y', o 'z') por un ángulo dado.

    Parameters:
    x (float): Coordenada x del punto.
    y (float): Coordenada y del punto.
    z (float): Coordenada z del punto.
    theta (float): Ángulo de rotación en radianes.
    eje (str): Eje de rotación ('x', 'y' o 'z').

    Returns:
    np.ndarray: Vector rotado como array de tamaño 3.
    """
    if eje.lower() == 'x':
        return rot_x(x, y, z, theta)
    elif eje.lower() == 'y':
        return rot_y(x, y, z, theta)
    elif eje.lower() == 'z':
        return rot_z(x, y, z, theta)
    else:
        raise ValueError("El eje debe ser 'x', 'y' o 'z'.")