// Cache name
const CACHE_NAME = 'farmer-dashboard-cache-v1';
const urlsToCache = [
    '/',
    '/static/img/core-img/logo.png',
//    '/static/icons/icon-512x512.png',
    '/static/manifest.json'
];

// Install the service worker
self.addEventListener('install', (event) => {
    event.waitUntil(
        caches.open(CACHE_NAME).then((cache) => {
            console.log('Opened cache');
            return cache.addAll(urlsToCache);
        })
    );
});

// Fetch files from cache or network
self.addEventListener('fetch', (event) => {
    event.respondWith(
        caches.match(event.request).then((response) => {
            return response || fetch(event.request);
        })
    );
});
