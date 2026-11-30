export class EventBus {
    constructor() {
        this.listeners = new Map();
    }

    on(eventName, listener) {
        if (typeof listener !== 'function') {
            throw new TypeError('Event listener must be a function');
        }
        if (!this.listeners.has(eventName)) this.listeners.set(eventName, new Set());
        this.listeners.get(eventName).add(listener);
        return () => this.off(eventName, listener);
    }

    once(eventName, listener) {
        let unsubscribe;
        unsubscribe = this.on(eventName, (payload) => {
            unsubscribe();
            listener(payload);
        });
        return unsubscribe;
    }

    off(eventName, listener) {
        const listeners = this.listeners.get(eventName);
        if (!listeners) return;
        listeners.delete(listener);
        if (listeners.size === 0) this.listeners.delete(eventName);
    }

    emit(eventName, payload) {
        const listeners = this.listeners.get(eventName);
        if (!listeners) return;
        for (const listener of [...listeners]) listener(payload);
    }
}
