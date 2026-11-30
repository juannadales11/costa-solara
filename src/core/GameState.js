import * as THREE from 'three';

export class GameState {
    constructor(initialState, events) {
        return new Proxy({ ...initialState }, {
            set(target, key, value) {
                const previous = target[key];
                if (Object.is(previous, value)) return true;
                Reflect.set(target, key, value);
                events.emit('state:changed', { key, value, previous });
                return true;
            }
        });
    }

    static snapshot(state) {
        return { ...state };
    }

    static normalizarPartida(datos, idFallback) {
        if (!datos || typeof datos !== 'object' || Array.isArray(datos)) return null;

        const enteroSeguro = (valor, defecto, minimo, maximo) =>
            Number.isSafeInteger(valor) ? THREE.MathUtils.clamp(valor, minimo, maximo) : defecto;
        const numeroFinito = (valor, defecto, minimo, maximo) =>
            Number.isFinite(valor) ? THREE.MathUtils.clamp(valor, minimo, maximo) : defecto;
        const posicion = datos.posicion && typeof datos.posicion === 'object'
            ? datos.posicion
            : null;

        return {
            ...datos,
            dinero: enteroSeguro(datos.dinero, 1500, 0, 999999999),
            vida: enteroSeguro(datos.vida, 100, 0, 100),
            armadura: enteroSeguro(datos.armadura, 0, 0, 100),
            energia: enteroSeguro(datos.energia, 100, 0, 100),
            propiedades: Array.isArray(datos.propiedades) ? datos.propiedades : [],
            ropaComprada: Array.isArray(datos.ropaComprada) ? datos.ropaComprada : [],
            coleccionJuegos: Array.isArray(datos.coleccionJuegos) ? datos.coleccionJuegos : [],
            equipamiento: Array.isArray(datos.equipamiento) ? datos.equipamiento : [],
            ropaColor: Number.isSafeInteger(datos.ropaColor) ? datos.ropaColor : 0x353c3d,
            personaje: typeof datos.personaje === 'string' ? datos.personaje : 'Marco',
            posicion: {
                x: numeroFinito(posicion && posicion.x, 8.15, -2000, 2000),
                y: numeroFinito(posicion && posicion.y, 0, -100, 500),
                z: numeroFinito(posicion && posicion.z, 8.15, -2000, 2000)
            },
            arma: typeof datos.arma === 'string' ? datos.arma : 'Punos',
            idPartida: typeof datos.idPartida === 'string' && datos.idPartida
                ? datos.idPartida
                : (typeof idFallback === 'string' ? idFallback : null)
        };
    }
}
