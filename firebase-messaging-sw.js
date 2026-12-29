importScripts('https://www.gstatic.com/firebasejs/10.12.2/firebase-app-compat.js');
importScripts('https://www.gstatic.com/firebasejs/10.12.2/firebase-messaging-compat.js');

firebase.initializeApp({
  apiKey: "AIzaSyCQD-U8hvBf_1YMWRvY6PpIUjX3lXM_MdA",
  authDomain: "kadrola-346c3.firebaseapp.com",
  projectId: "kadrola-346c3",
  storageBucket: "kadrola-346c3.firebasestorage.app",
  messagingSenderId: "1033641011587",
  appId: "1:1033641011587:web:a3c34153f1e4f4990a2eb6"
});

const messaging = firebase.messaging();

messaging.onBackgroundMessage((payload) => {
  const title = payload.notification?.title || 'Kadrola';
  const options = {
    body: payload.notification?.body || 'Yeni bir ilan veya duyuru var!',
    icon: '/icon-192.png',
    badge: '/icon-192.png',
    data: { url: payload.fcmOptions?.link || 'https://kadrola.site/' }
  };
  self.registration.showNotification(title, options);
});

self.addEventListener('notificationclick', (event) => {
  event.notification.close();
  const targetUrl = event.notification.data?.url || 'https://kadrola.site/';
  event.waitUntil(clients.openWindow(targetUrl));
});
