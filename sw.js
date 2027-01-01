const CACHE_NAME = "artifex-v3";
const APP_FILES = [
  "./",
  "./index.html",
  "./manifest.webmanifest",
  "./paintings.json",
  "./Icons/artifix-icon-180.png",
  "./Icons/artifix-icon-192.png",
  "./Icons/artifix-icon-512.png",
  "./Icons/artifix-icon-1024.png",
  "./Pictures%20Vault/A%20Bar%20at%20the%20Folies-Berg%C3%A8re/A%20Bar%20at%20the%20Folies-Berg%C3%A8re.jpg",
  "./Pictures%20Vault/Bal%20du%20moulin%20de%20la%20Galette/Bal%20du%20moulin%20de%20la%20Galette.jpg",
  "./Pictures%20Vault/Girl%20Reading%20a%20Letter%20at%20an%20Open%20Window/Girl%20Reading%20a%20Letter%20at%20an%20Open%20Window.jpg",
  "./Pictures%20Vault/Girl%20with%20a%20Pearl%20Earring/Girl%20with%20a%20Pearl%20Earring.webp",
  "./Pictures%20Vault/Impression%2C%20Sunrise/Impression%2C%20Sunrise.jpg",
  "./Pictures%20Vault/Judith%20Beheading%20Holofernes/Judith%20Beheading%20Holofernes.jpg",
  "./Pictures%20Vault/Lady%20with%20an%20Ermine/Lady%20with%20an%20Ermine.jpg",
  "./Pictures%20Vault/Las%20Meninas/Las%20Meninas.jpg",
  "./Pictures%20Vault/Liberty%20Leading%20the%20People/Liberty%20Leading%20the%20People.jpg",
  "./Pictures%20Vault/Medusa/Medusa.jpg",
  "./Pictures%20Vault/Mona%20Lisa/Mona%20Lisa.webp",
  "./Pictures%20Vault/Mr%20and%20Mrs%20Andrews/Mr%20and%20Mrs%20Andrews.jpg",
  "./Pictures%20Vault/Napoleon%20Crossing%20the%20Alps/Napoleon%20Crossing%20the%20Alps.jpg",
  "./Pictures%20Vault/Olympia/Olympia.jpg",
  "./Pictures%20Vault/Piet%C3%A0/Piet%C3%A0.jpg",
  "./Pictures%20Vault/Primavera/Primavera.jpg",
  "./Pictures%20Vault/Saturn%20Devouring%20His%20Son/Saturn%20Devouring%20His%20Son.jpg",
  "./Pictures%20Vault/Sistine%20Madonna/Sistine%20Madonna.jpg",
  "./Pictures%20Vault/Sunflowers/Sunflowers.jpg",
  "./Pictures%20Vault/The%20Anatomy%20Lesson%20of%20Dr.%20Nicolaes%20Tulp/The%20Anatomy%20Lesson%20of%20Dr.%20Nicolaes%20Tulp.jpg",
  "./Pictures%20Vault/The%20Angelus/The%20Angelus.jpg",
  "./Pictures%20Vault/The%20Arnolfini%20Portrait/The%20Arnolfini%20Portrait.jpg",
  "./Pictures%20Vault/The%20Birth%20of%20Venus/The%20Birth%20of%20Venus.jpg",
  "./Pictures%20Vault/The%20Blue%20Boy/The%20Blue%20Boy.jpg",
  "./Pictures%20Vault/The%20Card%20Players/The%20Card%20Players.jpg",
  "./Pictures%20Vault/The%20Creation%20of%20Adam/The%20Creation%20of%20Adam.jpg",
  "./Pictures%20Vault/The%20Death%20of%20Marat/The%20Death%20of%20Marat.jpg",
  "./Pictures%20Vault/The%20Death%20of%20Socrates/The%20Death%20of%20Socrates.jpg",
  "./Pictures%20Vault/The%20Fighting%20Temeraire/The%20Fighting%20Temeraire.jpg",
  "./Pictures%20Vault/The%20Gleaners/The%20Gleaners.jpg",
  "./Pictures%20Vault/The%20Goldfinch/The%20Goldfinch.jpg",
  "./Pictures%20Vault/The%20Great%20Wave%20off%20Kanagawa/The%20Great%20Wave%20off%20Kanagawa.jpg",
  "./Pictures%20Vault/The%20Hay%20Wain/The%20Hay%20Wain.jpg",
  "./Pictures%20Vault/The%20Hunters%20in%20the%20Snow/The%20Hunters%20in%20the%20Snow.jpg",
  "./Pictures%20Vault/The%20Kiss/The%20Kiss.jpg",
  "./Pictures%20Vault/The%20Last%20Supper/The%20Last%20Supper.jpg",
  "./Pictures%20Vault/The%20Milkmaid/The%20Milkmaid.png",
  "./Pictures%20Vault/The%20Night%20Watch/The%20Night%20Watch.jpg",
  "./Pictures%20Vault/The%20Oxbow/The%20Oxbow.jpg",
  "./Pictures%20Vault/The%20Potato%20Eaters/The%20Potato%20Eaters.jpg",
  "./Pictures%20Vault/The%20Raft%20of%20the%20Medusa/The%20Raft%20of%20the%20Medusa.jpg",
  "./Pictures%20Vault/The%20School%20of%20Athens/The%20School%20of%20Athens.jpg",
  "./Pictures%20Vault/The%20Scream/The%20Scream.jpg",
  "./Pictures%20Vault/The%20Starry%20Night/The%20Starry%20Night.jpeg",
  "./Pictures%20Vault/The%20Swing/The%20Swing.jpg",
  "./Pictures%20Vault/The%20Third%20of%20May%201808/The%20Third%20of%20May%201808.jpg",
  "./Pictures%20Vault/The%20Tower%20of%20Babel/The%20Tower%20of%20Babel.jpg",
  "./Pictures%20Vault/The%20Virgin%20of%20the%20Rocks/The%20Virgin%20of%20the%20Rocks.jpg",
  "./Pictures%20Vault/The%20Young%20Hare/The%20Young%20Hare.jpg",
  "./Pictures%20Vault/Whistler%E2%80%99s%20Mother/Whistler%E2%80%99s%20Mother.jpg",
];

self.addEventListener("install", event => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then(cache => cache.addAll(APP_FILES))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", event => {
  event.waitUntil(
    caches.keys()
      .then(keys => Promise.all(
        keys.filter(key => key !== CACHE_NAME)
          .map(key => caches.delete(key))
      ))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", event => {
  if (event.request.method !== "GET") return;

  const url = new URL(event.request.url);
  const isFreshResource =
    event.request.mode === "navigate" ||
    url.pathname.endsWith("/index.html") ||
    url.pathname.endsWith("/paintings.json");

  if (isFreshResource) {
    event.respondWith(
      fetch(event.request)
        .then(response => {
          if (response && response.ok) {
            const copy = response.clone();
            caches.open(CACHE_NAME).then(cache => cache.put(event.request, copy));
          }
          return response;
        })
        .catch(() => caches.match(event.request))
    );
    return;
  }

  event.respondWith(
    caches.match(event.request).then(cached => {
      if (cached) return cached;

      return fetch(event.request).then(response => {
        if (!response || response.status !== 200 || response.type === "opaque") {
          return response;
        }

        const copy = response.clone();
        caches.open(CACHE_NAME).then(cache => cache.put(event.request, copy));
        return response;
      });
    })
  );
});
