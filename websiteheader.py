/* 1. Force the header wrapper to compress completely */
#masthead, .site-header, header, .header-main {
    background-color: #ffffff !important;
    position: fixed !important;
    top: 0 !important;
    left: 0 !important;
    width: 100% !important;
    z-index: 99999 !important;
    padding-top: 0 !important;
    padding-bottom: 0 !important;
    margin-top: 0 !important;
    margin-bottom: 0 !important;
    min-height: unset !important;
    height: auto !important;
    box-shadow: 0px 2px 8px rgba(0, 0, 0, 0.08);
}

/* Force logo to enlarge and override wrapper limits */
#masthead img, .site-header img, header img, .custom-logo {
    max-height: 65px !important;
    height: 65px !important;
    width: auto !important;
    max-width: none !important;
    margin-top: 0 !important;
    margin-bottom: 0 !important;
    transform: scale(1.3) !important;
    transform-origin: left center !important;
}

/* Remove height caps on the logo link container */
#masthead .site-branding a,
.site-header .custom-logo-link,
header .site-logo {
    display: flex !important;
    align-items: center !important;
    max-height: none !important;
    overflow: visible !important;
}

/* 3. Strip padding from header containers, rows, and nav columns */
#masthead .site-branding,
#masthead .main-navigation,
#masthead .header-wrapper,
#masthead .ast-builder-grid-row,
#masthead .site-header-focus-item,
header .elementor-container,
header .elementor-row {
    padding-top: 0 !important;
    padding-bottom: 0 !important;
    margin-top: 0 !important;
    margin-bottom: 0 !important;
    min-height: unset !important;
}

/* 4. Align navigation links cleanly */
#masthead a, .site-header a, header a,
.main-navigation a, .nav-menu a {
    color: #111111 !important;
    line-height: 1.2 !important;
}

/* 5. Adjust page push-down so hero image sits right under the compact header */
body {
    padding-top: 55px !important;
}

/* Change primary menu links to blue on hover with a smooth transition */
#masthead a:hover, 
.site-header a:hover, 
header a:hover, 
.main-navigation a:hover, 
.nav-menu a:hover {
    color: #526EF0 !important;
    transition: color 0.2s ease-in-out;
}

/* Reset filters, opacity, and blend modes on the logo image */
#masthead img.custom-logo,
#masthead .site-branding img,
header .site-logo img,
header img {
    filter: none !important;
    -webkit-filter: none !important;
    opacity: 1 !important;
    mix-blend-mode: normal !important;
}

/* Hide duplicate logo element in the header */
#masthead .site-branding img:nth-of-type(2),
#masthead .custom-logo-link img:nth-of-type(2),
header .site-logo img:nth-of-type(2),
header img.transparent-custom-logo {
    display: none !important;
}

/* Force-hide common secondary/sticky/transparent logo classes */
#masthead .sticky-custom-logo,
#masthead .transparent-custom-logo,
#masthead img.secondary-logo,
#masthead .logo-sticky,
header .sticky-logo,
header .transparent-logo {
    display: none !important;
}

/* FORCE COMPACT POPUP CONTAINER */
.ast-mobile-popup-drawer.active,
.ast-mobile-popup-drawer.active .ast-mobile-popup-inner {
    position: absolute !important;
    top: 60px !important;
    right: 10px !important;
    left: auto !important;
    bottom: auto !important;
    width: 250px !important;
    height: auto !important;
    max-height: fit-content !important;
    min-height: unset !important;
    padding: 10px !important;
    box-shadow: 0 10px 25px rgba(0,0,0,0.2) !important;
    border-radius: 8px !important;
}

/* KILL ALL VERTICAL FLEX-SPACING */
.ast-mobile-popup-inner,
.ast-mobile-popup-content,
.ast-mobile-popup-header {
    display: block !important;
    height: auto !important;
    min-height: 0 !important;
    margin: 0 !important;
    padding: 0 !important;
}

/* COMPACT ICON & CLOSE BUTTON */
.ast-mobile-popup-header {
    margin-bottom: 10px !important;
}

/* COMPACT MENU ITEMS */
.ast-mobile-popup-content .main-header-menu .menu-item a {
    padding: 6px 10px !important;
    line-height: 1.2 !important;
}

/* 1. Tighten padding/margins around the profile icon and header section */
.ast-mobile-popup-header,
.ast-mobile-popup-drawer .ast-mobile-popup-header,
.ast-mobile-popup-content .ast-header-account {
    padding: 0 !important;
    margin-top: 0 !important;
    margin-bottom: 5px !important;
    min-height: unset !important;
}

.ast-mobile-popup-content .ast-header-account img,
.ast-mobile-popup-content .ast-header-account svg,
.ast-mobile-popup-content .account-icon {
    margin: 0 auto !important;
    padding: 0 !important;
}

/* 2. Cap drawer height and enable vertical scrolling for submenus */
.ast-mobile-popup-drawer.active .ast-mobile-popup-inner,
.ast-mobile-popup-inner,
.ast-mobile-popup-content {
    max-height: 70vh !important; /* Limits box to 70% of screen height */
    overflow-y: auto !important;  /* Adds vertical scrollbar when content overflows */
    -webkit-overflow-scrolling: touch; /* Smooth scrolling on mobile */
}

/* 3. Style the scrollbar to keep it subtle */
.ast-mobile-popup-inner::-webkit-scrollbar,
.ast-mobile-popup-content::-webkit-scrollbar {
    width: 4px;
}

.ast-mobile-popup-inner::-webkit-scrollbar-thumb,
.ast-mobile-popup-content::-webkit-scrollbar-thumb {
    background: #cccccc;
    border-radius: 4px;
}

/* Force-hide duplicate second logo in Astra Header */
.site-branding .site-logo-img a:nth-of-type(2),
.site-branding .custom-logo-link img + img,
.ast-header-break-point .site-branding .custom-logo-link + a,
.site-branding img.transparent-custom-logo {
    display: none !important;
}
