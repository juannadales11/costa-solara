export class SaveSystem {
    constructor() {
        this.db = null;
        this.DB_NAME = 'ViceCityNextGenDB';
        this.DB_VERSION = 3;
        this.STORE_NAME = 'partidas';
        this.SAVE_VERSION = 1;
    }

    async iniciar() {
        return new Promise((resolve, reject) => {
            if (!('indexedDB' in window) || !window.indexedDB) {
                reject(new Error('IndexedDB no esta disponible'));
                return;
            }
            const request = indexedDB.open(this.DB_NAME, this.DB_VERSION);
            request.onupgradeneeded = (event) => {
                const db = event.target.result;
                if (!db.objectStoreNames.contains(this.STORE_NAME)) {
                    db.createObjectStore(this.STORE_NAME, { keyPath: 'id' });
                }
            };
            request.onsuccess = (event) => {
                this.db = event.target.result;
                resolve();
            };
            request.onerror = () => reject(request.error);
        });
    }

    async guardar(id, datos) {
        return new Promise((resolve, reject) => {
            if (!this.db || !id || typeof id !== 'string') {
                resolve(false);
                return;
            }
            if (!datos || typeof datos !== 'object') {
                resolve(false);
                return;
            }
            const tx = this.db.transaction([this.STORE_NAME], 'readwrite');
            const store = tx.objectStore(this.STORE_NAME);
            const registro = {
                id,
                datos,
                fecha: new Date().toISOString(),
                schemaVersion: this.SAVE_VERSION
            };
            const req = store.put(registro);
            req.onsuccess = () => resolve(true);
            req.onerror = () => reject(req.error);
            tx.onerror = () => reject(tx.error);
        });
    }

    async cargar(id) {
        return new Promise((resolve) => {
            if (!this.db || !id || typeof id !== 'string') {
                resolve(null);
                return;
            }
            const tx = this.db.transaction([this.STORE_NAME], 'readonly');
            const req = tx.objectStore(this.STORE_NAME).get(id);
            req.onsuccess = () => resolve(req.result ? this.migrar(req.result) : null);
            req.onerror = () => resolve(null);
        });
    }

    migrar(registro) {
        const datos = registro && registro.datos ? registro.datos : registro;
        if (!datos || typeof datos !== 'object' || Array.isArray(datos)) return null;
        return {
            ...datos,
            idPartida: registro && registro.id ? registro.id : datos.idPartida
        };
    }

    async obtenerTodas() {
        return new Promise((resolve) => {
            if (!this.db) {
                resolve([]);
                return;
            }
            const tx = this.db.transaction([this.STORE_NAME], 'readonly');
            const req = tx.objectStore(this.STORE_NAME).getAll();
            req.onsuccess = () => resolve(req.result || []);
            req.onerror = () => resolve([]);
        });
    }

    async borrar(id) {
        return new Promise((resolve) => {
            if (!this.db || !id || typeof id !== 'string') {
                resolve(false);
                return;
            }
            const tx = this.db.transaction([this.STORE_NAME], 'readwrite');
            tx.objectStore(this.STORE_NAME).delete(id);
            tx.oncomplete = () => resolve(true);
            tx.onerror = () => resolve(false);
        });
    }
}
