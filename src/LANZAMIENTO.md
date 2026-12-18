# Lanzamiento de una web (checklist para evitar bloqueos en Google)

Lección (Saori, 2026-12-18): se verificó en Search Console con la web cerrada (`Disallow: /`).
Google guardó ese robots.txt ~24 h y siguió diciendo "bloqueada por robots.txt" tras abrirla.

1. Mientras la web esté cerrada: solo `noindex` en las páginas. robots.txt con `Allow: /`, NUNCA `Disallow: /`. Sin sitemap.
2. La verificación de Search Console no depende de abrir la web: se puede hacer en cualquier momento.
3. Al abrir (`python src/seo.py lanzar`), publicar y comprobar en directo robots.txt, meta robots y sitemap.
4. Search Console > Configuración > informe de robots.txt > "Solicitar un nuevo rastreo" justo tras abrir.
5. Solo entonces: enviar sitemap, "Probar URL publicada" y "Solicitar indexación" de las páginas principales.
6. No hacer pruebas en Search Console antes del paso 4: la herramienta mantiene su propia copia en caché.
