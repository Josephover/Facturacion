// Funciones de utilidad
console.log('Sistema de Facturación - Inicializado');

// Validar formularios Bootstrap
(function() {
    'use strict';
    window.addEventListener('load', function() {
        let forms = document.getElementsByClassName('needs-validation');
        let validation = Array.prototype.filter.call(forms, function(form) {
            form.addEventListener('submit', function(event) {
                if (form.checkValidity() === false) {
                    event.preventDefault();
                    event.stopPropagation();
                }
                form.classList.add('was-validated');
            }, false);
        });
    }, false);
})();

// Confirmar acciones destructivas
function confirmar(mensaje = '¿Estás seguro?') {
    return confirm(mensaje);
}

// Formatear moneda
function formatearMoneda(valor) {
    return new Intl.NumberFormat('es-ES', {
        style: 'currency',
        currency: 'USD'
    }).format(valor);
}

// Copiar al portapapeles
function copiarAlPortapapeles(texto) {
    navigator.clipboard.writeText(texto).then(function() {
        alert('Copiado al portapapeles');
    });
}

// Log de eventos
document.addEventListener('DOMContentLoaded', function() {
    console.log('DOM completamente cargado');
});
