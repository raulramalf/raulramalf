<div align="center">

<img src="./assets/header.svg" width="100%" alt="Raúl Ramírez Alfaro — Desarrollador Backend & Full-Stack"/>

<a href="https://portfoleraul.vercel.app"><img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=20&duration=3000&pause=900&color=67E8F9&center=true&vCenter=true&width=760&lines=M%C3%B3dulos+de+Odoo+a+medida+con+Python+%2B+PostgreSQL;APIs+REST+con+Java+%2F+Spring+Boot+y+Laravel;Automatizaci%C3%B3n+de+procesos+con+IA%3A+n8n+%C2%B7+Make;De+la+idea+al+despliegue%3A+Docker+%2B+CI;Buscando+mi+pr%C3%B3ximo+equipo+%E2%80%94+Sevilla+o+remoto+%F0%9F%9A%80" alt="Qué hago"/></a>

<p>
<a href="https://portfoleraul.vercel.app"><img src="https://img.shields.io/badge/Portfolio-portfoleraul.vercel.app-0ea5e9?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio"/></a>
<a href="https://www.linkedin.com/in/raul-ram%C3%ADrez-alfaro-539433275/"><img src="https://img.shields.io/badge/LinkedIn-Conectemos-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
<img src="https://img.shields.io/badge/Estado-Open_to_work-22c55e?style=for-the-badge" alt="Open to work"/>
<img src="https://img.shields.io/badge/Sevilla_·_Remoto-334155?style=for-the-badge&logo=googlemaps&logoColor=white" alt="Sevilla o remoto"/>
</p>

<a href="https://github.com/raulramalf"><img src="https://komarev.com/ghpvc/?username=raulramalf&label=Visitas+al+perfil&color=6366f1&style=flat-square" alt="Visitas"/></a>

</div>

<br/>

> [!TIP]
> **¿Tienes 30 segundos?** Desarrollador backend con experiencia en empresa desarrollando **módulos de Odoo (Python + PostgreSQL)** e **integraciones de APIs**. Programo en **Java/Spring Boot, PHP/Laravel y Node**, con frontend en **React, Vue y Angular**, y automatizo procesos con **n8n, Make e IA**. Titulado en **DAW (2026)**. Busco puesto en **Sevilla o en remoto**.

<details>
<summary><b>🇬🇧 English summary</b></summary>
<br/>

Backend developer based in **Seville, Spain** (open to **remote**). Hands-on company experience building **custom Odoo modules (Python + PostgreSQL)**, integrating external APIs and customizing QWeb views and reports. Comfortable with **Java/Spring Boot, PHP/Laravel and Node.js**, plus **React, Vue and Angular** on the frontend. I specialise in **AI-driven process automation** with n8n and Make. Higher Technician degree in Web Application Development (2026). English: B2–C1.

</details>

<br/>

<img src="./assets/sections/aporto.svg" width="100%" alt="01 · Qué aporto a tu equipo"/>

<img src="./assets/value.svg" width="100%" alt="Backend & ERP · Full-Stack Web · Automatización + IA"/>

<br/><br/>

<img src="./assets/sections/trayectoria.svg" width="100%" alt="02 · Trayectoria"/>

<img src="./assets/timeline.svg" width="100%" alt="Trayectoria 2022 – hoy"/>

<details>
<summary><b>💼 Ver experiencia en detalle</b></summary>
<br/>

#### 🟣 Desarrollador Backend — Ingetexia Projects · ene 2026 – jun 2026 · Sevilla
- Desarrollo de **módulos personalizados de Odoo en Python**, adaptados a los procesos internos de la empresa.
- **Integración de APIs externas** con Odoo para centralizar datos y automatizar procesos operativos.
- Personalización de **vistas, plantillas e informes con XML y QWeb**.
- Gestión y **optimización de PostgreSQL** para mantener integridad y rendimiento.
- Depuración y mantenimiento de código existente para mejorar la estabilidad.

#### 🔵 Desarrollador Web — CodeArts Solutions · ene 2025 – jun 2025 · Sevilla
- Aplicaciones web con **React, PHP y JavaScript**.
- Proyectos con **Docker, Symfony, Laravel y DynamoDB**.
- Trabajo en equipo con **Git/GitHub** (ramas, pull requests, revisiones).

#### ⚪ Técnico de soporte informático — MPE · 2024 · Sevilla
- Mantenimiento y configuración de equipos, resolución de incidencias de software.

#### 🎓 Formación
- **Técnico Superior en Desarrollo de Aplicaciones Web** — CESUR Cartuja (2024 – 2026)
- **Técnico en Sistemas Microinformáticos y Redes** — CESUR Cartuja (2022 – 2024)

</details>

<br/>

<img src="./assets/sections/proyectos.svg" width="100%" alt="03 · Proyectos destacados"/>

<p align="center">
<a href="https://browse-me.vercel.app"><img src="./assets/projects/browseme.svg" width="49%" alt="BrowseMe"/></a>
<a href="https://makeupbyyona.es"><img src="./assets/projects/makeup.svg" width="49%" alt="Makeup by Yona"/></a>
</p>
<p align="center">
<a href="https://github.com/raulramalf/SelectoAsesores"><img src="./assets/projects/selecto.svg" width="49%" alt="Selecto Asesores"/></a>
<a href="https://github.com/raulramalf/Invoicely-App"><img src="./assets/projects/invoicely.svg" width="49%" alt="Invoicely PRO"/></a>
</p>
<p align="center">
<a href="https://rros-xi.vercel.app"><img src="./assets/projects/lily.svg" width="49%" alt="Lily OS"/></a>
<a href="https://dungeons-for-dummies.vercel.app"><img src="./assets/projects/dungeons.svg" width="49%" alt="Dungeons for Dummies"/></a>
</p>

<details>
<summary><b>🔧 Cómo están construidos (decisiones técnicas)</b></summary>
<br/>

**🔎 [BrowseMe](https://github.com/raulramalf/BrowseMe)** — Java 25 · Spring Boot 4.1 · Spring AI · React 19 · PostgreSQL
- **Arquitectura hexagonal**: dominio en Java puro; un test de **ArchUnit** falla si el dominio importa Spring, JPA o Jsoup.
- La **nota de 0 a 10 la calcula el código**, nunca la IA: misma página, misma nota. 37 reglas (SEO, captación, diseño).
- La IA local (**Ollama**) solo explica y prioriza hallazgos ya verificados; su salida se valida.
- Descarga de páginas con **protección anti-SSRF**. Se distribuye con Docker Compose y como app de escritorio.

**💄 Makeup by Yona** — Laravel 13 · Angular 21 · Stripe · MySQL — *web en producción, hecha en equipo*
- **API REST en Laravel + SPA en Angular** standalone, independientes y comunicadas por HTTP.
- Compra de cursos con **Stripe Checkout** (también como invitado): la cuenta se crea al confirmarse el pago con un **webhook firmado e idempotente**.
- Contenido protegido validado en servidor, accesos con caducidad y avisos por correo, *rate limiting* en formularios.
- Tests de backend (auth, pedidos, webhooks, ofertas) y despliegue propio con **Nginx + systemd**.

**🏛️ [Selecto Asesores](https://github.com/raulramalf/SelectoAsesores)** — Laravel 12 · Vue 3 · Inertia · PostgreSQL · Redis
- Monolito con **Inertia**: páginas Vue sin API intermedia. Tres áreas separadas por **middleware de rol**.
- **2FA con TOTP** (código QR) y recuperación de contraseña. KPIs y retención con **Chart.js**.
- Un flujo **n8n** envía noticias fiscales por webhook a una cola; el asesor las aprueba antes de publicarlas.
- Entorno completo con **Docker Compose** (Nginx, PHP, PostgreSQL, Redis, Node) y tests con **Pest**.

**🧾 [Invoicely PRO](https://github.com/raulramalf/Invoicely-App)** — React · Node.js/Express · PostgreSQL
- Cálculo de IVA e IRPF por factura y **previsión trimestral de Modelos 303 y 130**.
- **PDF vectorial** con PDFKit y exportación ejecutiva a Excel/CSV. **Multi-tenant** por usuario e **i18n ES/EN/DE**.

**🌸 [Lily OS](https://github.com/raulramalf/RROS)** — C · Qt 6/QML · Arch Linux · GitHub Actions
- Escritorio propio (**Lily Shell**, Qt Quick) sobre KWin/Wayland. Herramientas de sistema en **C** probadas con ASan/UBSan.
- Una sola ISO que mide RAM, CPU y GPU en cada arranque y elige nivel. ~650 MB de RAM en reposo.
- **CI** que construye la ISO y la arranca en **QEMU** con ~150 comprobaciones (BIOS, UEFI y cifrado).

**🐉 [Dungeons for Dummies](https://github.com/raulramalf/Dungeons-for-Dummies)** — Laravel 13 · PHP 8.5 · MySQL · Vite
- Optimización real: vídeos de fondo **de 35 MB a ~3 MB**, fuentes autoalojadas, `three.js` cargado de forma diferida.
- Despliegue de Laravel en **Vercel** (serverless) resolviendo sus limitaciones de disco y sesión.

</details>

<details>
<summary><b>📁 Otros proyectos</b></summary>
<br/>

| Proyecto | Qué es | Stack |
|---|---|---|
| [Taskflow](https://github.com/raulramalf/Taskflow) | Gestor Kanban con drag & drop, subtareas y gráficas | React · Laravel 11 · MySQL |
| [Método ESN](https://github.com/raulramalf/Metodoesn) | Web y reservas para un centro de entrenamiento, en 3 idiomas | PHP 8 · SQLite · JS |
| [Modus Operandi](https://github.com/raulramalf/ModusOperandi) | Migración de WordPress a web estática con CMS headless | Astro · Sanity · Cloudflare · Make |
| [Portfolio](https://github.com/raulramalf/Portfole) | Mi portfolio personal | React 19 · Tailwind 4 · Framer Motion |

</details>

<br/>

<img src="./assets/sections/stack.svg" width="100%" alt="04 · Stack tecnológico"/>

<img src="./assets/marquee.svg" width="100%" alt="Tecnologías"/>

<div align="center">

<table>
<tr>
<td align="center" width="25%"><b>Backend</b><br/><br/><img src="https://skillicons.dev/icons?i=py,java,spring,php,laravel,symfony,nodejs,express&perline=4" alt="Backend"/></td>
<td align="center" width="25%"><b>Frontend</b><br/><br/><img src="https://skillicons.dev/icons?i=react,ts,vue,angular,nextjs,astro,tailwind,js&perline=4" alt="Frontend"/></td>
<td align="center" width="25%"><b>Datos</b><br/><br/><img src="https://skillicons.dev/icons?i=postgres,mysql,mongodb,redis,sqlite,dynamodb&perline=3" alt="Datos"/></td>
<td align="center" width="25%"><b>DevOps</b><br/><br/><img src="https://skillicons.dev/icons?i=docker,githubactions,linux,nginx,git,postman&perline=3" alt="DevOps"/></td>
</tr>
</table>

<img src="https://img.shields.io/badge/Odoo-714B67?style=for-the-badge&logo=odoo&logoColor=white" alt="Odoo"/>
<img src="https://img.shields.io/badge/n8n-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"/>
<img src="https://img.shields.io/badge/Make-6D00CC?style=for-the-badge&logo=make&logoColor=white" alt="Make"/>
<img src="https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama"/>
<img src="https://img.shields.io/badge/Claude_Code-D97757?style=for-the-badge&logo=claude&logoColor=white" alt="Claude Code"/>
<img src="https://img.shields.io/badge/Stripe-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Stripe"/>
<img src="https://img.shields.io/badge/Jira_·_Scrum-0052CC?style=for-the-badge&logo=jira&logoColor=white" alt="Jira"/>

</div>

<br/>

<img src="./assets/sections/actividad.svg" width="100%" alt="05 · Actividad"/>

<img src="https://raw.githubusercontent.com/raulramalf/raulramalf/output/stats.svg" width="100%" alt="Estadísticas de GitHub"/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/raulramalf/raulramalf/output/github-snake-dark.svg"/>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/raulramalf/raulramalf/output/github-snake.svg"/>
  <img alt="Serpiente comiéndose mis contribuciones" src="https://raw.githubusercontent.com/raulramalf/raulramalf/output/github-snake-dark.svg" width="100%"/>
</picture>

<br/><br/>

<img src="./assets/sections/trabajo.svg" width="100%" alt="06 · Cómo trabajo"/>

| | |
|---|---|
| 🧱 **Código mantenible** | Arquitectura clara (hexagonal, capas), tests donde importan y README que cualquiera puede seguir. |
| 🔐 **Seguridad por defecto** | 2FA, webhooks firmados e idempotentes, *rate limiting*, protección anti-SSRF. |
| 📦 **Hasta producción** | Docker, CI con GitHub Actions y despliegue en Vercel, Cloudflare o servidor propio. |
| 🤖 **IA con criterio** | Uso IA para automatizar y acelerar, pero las reglas de negocio las decide el código y las reviso yo. |
| 🤝 **Equipo** | Git con ramas y PRs, Jira y Scrum. Me adapto rápido a código existente: es lo que hice con Odoo. |

<br/>

<div align="center">
<img src="./assets/footer.svg" width="100%" alt="¿Hablamos?"/>

<a href="https://www.linkedin.com/in/raul-ram%C3%ADrez-alfaro-539433275/"><b>LinkedIn</b></a> · <a href="https://portfoleraul.vercel.app"><b>Portfolio</b></a> · <a href="https://github.com/raulramalf?tab=repositories"><b>Repositorios</b></a>
</div>
