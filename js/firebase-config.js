/* ========================================
   CONFIGURACION DE FIREBASE PARA LA WEB PUBLICA
   ----------------------------------------
   Con esto, cada reserva hecha en touresbaratos.com llega sola al panel admin.

   Copia aqui los mismos datos que pusiste en el admin (Configuracion > Firebase):
   apiKey, authDomain, databaseURL y projectId. Estos datos NO son secretos
   (Firebase los muestra en toda web que lo usa); la seguridad la dan las reglas
   de la base de datos. Ver instrucciones en el mensaje de entrega.

   Si se pone en null, la web sigue funcionando igual: la reserva se confirma
   por WhatsApp, pero no llega sola al admin.
   ======================================== */
window.TB_FIREBASE_CONFIG = {
    apiKey: "AIzaSyCA3XcM0s5xqHXWrMUQBOugokEQZhLMKXU",
    authDomain: "tours-baratos-892b2.firebaseapp.com",
    databaseURL: "https://tours-baratos-892b2-default-rtdb.firebaseio.com",
    projectId: "tours-baratos-892b2"
};

/* Ejemplo (reemplaza null por algo asi):
window.TB_FIREBASE_CONFIG = {
    apiKey: "AIza...",
    authDomain: "tu-proyecto.firebaseapp.com",
    databaseURL: "https://tu-proyecto-default-rtdb.firebaseio.com",
    projectId: "tu-proyecto"
};
*/
