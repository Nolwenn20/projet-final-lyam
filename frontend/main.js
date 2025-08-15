window.addEventListener('DOMContentLoaded', async () => {
    // Toast notification
    function showToast(msg, type = 'info') {
        let toast = document.createElement('div');
        toast.className = 'toast';
        if (type === 'error') toast.style.background = '#e53935';
        if (type === 'success') toast.style.background = '#43a047';
        toast.textContent = msg;
        document.body.appendChild(toast);
        setTimeout(() => toast.classList.add('show'), 50);
        setTimeout(() => { toast.classList.remove('show'); setTimeout(()=>toast.remove(),500); }, 3000);
    }
    // Navigation
    const sections = {
        accueil: document.getElementById('page-accueil'),
        users: document.getElementById('page-users'),
        transactions: document.getElementById('page-transactions'),
        services: document.getElementById('page-services'),
        taux: document.getElementById('page-taux')
    };
    const navButtons = document.querySelectorAll('.nav button');
    navButtons.forEach(btn => {
        btn.addEventListener('click', e => {
            Object.values(sections).forEach(sec => sec.classList.remove('active'));
            navButtons.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            const page = btn.getAttribute('data-page');
            if (sections[page]) sections[page].classList.add('active');
            if (page === 'users') loadUsers();
            if (page === 'transactions') loadTransactions();
            if (page === 'services') loadServices();
            if (page === 'taux') loadTaux();
        });
    });
    // Par défaut, surbrillance accueil
    navButtons.forEach(b => b.classList.remove('active'));
    navButtons[0].classList.add('active');
    Object.values(sections).forEach(sec => sec.classList.remove('active'));
    sections.accueil.classList.add('active');

    // Affichage dynamique des tableaux
    function renderTable(container, columns, rows, emptyMsg = 'Aucune donnée à afficher') {
        if (!rows || rows.length === 0) {
            container.innerHTML = `<div style='text-align:center;color:#888;'>${emptyMsg}</div>`;
            return;
        }
        // Affichage mobile : cartes
        if (window.innerWidth <= 700) {
            let cards = rows.map(row => {
                let html = columns.map(col => {
                    let label = `<strong>${col.label} :</strong> `;
                    let val = row[col.key];
                    if (col.key === 'statut') {
                        let cls = val === 'validee' ? 'status validee' : val === 'en_attente' ? 'status en-attente' : val === 'annulee' ? 'status annulee' : '';
                        return `${label}<span class='${cls}'>${val || ''}</span>`;
                    }
                    if (typeof val === 'boolean') {
                        return `${label}<span style='color:${val ? '#388e3c':'#e53935'};font-weight:600;'>${val ? 'Oui' : 'Non'}</span>`;
                    }
                    return `${label}${val !== undefined && val !== null ? val : ''}`;
                }).join('<br>');
                return `<div class='card'>${html}</div>`;
            }).join('');
            container.innerHTML = `<div class='card-list'>${cards}</div>`;
            return;
        }
        // Desktop : tableau
        let thead = '<thead><tr>' + columns.map(col => `<th>${col.label}</th>`).join('') + '</tr></thead>';
        let tbody = '<tbody>' + rows.map(row =>
            '<tr>' + columns.map(col => {
                let val = row[col.key];
                if (col.key === 'statut') {
                    let cls = val === 'validee' ? 'status validee' : val === 'en_attente' ? 'status en-attente' : val === 'annulee' ? 'status annulee' : '';
                    return `<td><span class='${cls}'>${val || ''}</span></td>`;
                }
                if (typeof val === 'boolean') {
                    return `<td><span style='color:${val ? '#388e3c':'#e53935'};font-weight:600;'>${val ? 'Oui' : 'Non'}</span></td>`;
                }
                return `<td>${val !== undefined && val !== null ? val : ''}</td>`;
            }).join('') + '</tr>'
        ).join('') + '</tbody>';
        container.innerHTML = `<table>${thead}${tbody}</table>`;
    }

    function showLoader(container) {
        container.innerHTML = "<div class='loader'></div>";
    }
    function showError(container, msg) {
        container.innerHTML = `<span style='color:#e53935;font-weight:500;'>${msg}</span>`;
    }

    // Préchargement des données de chaque section
    let usersCache = null, txsCache = null, svcsCache = null, tauxCache = null;
    // Accueil (API info)
    const desc = document.getElementById('api-description');
    const servicesList = document.getElementById('services-supportes');
    const status = document.getElementById('api-status');
    try {
        const res = await fetch('http://localhost:8000/');
        if (!res.ok) throw new Error('API non accessible');
        const data = await res.json();
        desc.textContent = data.description;
        servicesList.innerHTML = '';
        (data.services_supportes || []).forEach(s => {
            const li = document.createElement('li');
            li.textContent = s;
            servicesList.appendChild(li);
        });
        status.textContent = data.status || '';
        status.style.color = '#2e7d32';
        // Précharger les données
        fetch('http://localhost:8000/api/v1/users').then(r=>r.ok?r.json():[]).then(u=>usersCache=(u.items||u)).catch(()=>{});
        fetch('http://localhost:8000/api/v1/transactions').then(r=>r.ok?r.json():[]).then(t=>txsCache=(t.items||t)).catch(()=>{});
        fetch('http://localhost:8000/api/v1/services').then(r=>r.ok?r.json():[]).then(s=>svcsCache=(s.items||s)).catch(()=>{});
        fetch('http://localhost:8000/api/v1/taux').then(r=>r.ok?r.json():[]).then(t=>tauxCache=(t.items||t)).catch(()=>{});

        async function loadUsers() {
            const el = document.getElementById('users-list');
            showLoader(el);
            try {
                let users = usersCache;
                if (!users) {
                    const res = await fetch('http://localhost:8000/api/v1/users');
                    if (!res.ok) throw new Error('API');
                    users = await res.json();
                    if (!Array.isArray(users) && users.items) users = users.items;
                    usersCache = users;
                }
                renderTable(el, [
                    {key:'nom',label:'Nom'},
                    {key:'prenom',label:'Prénom'},
                    {key:'email',label:'Email'},
                    {key:'role',label:'Rôle'},
                    {key:'telephone',label:'Téléphone'}
                ], users, 'Aucun utilisateur.');
            } catch {
                showError(el, 'Erreur de chargement des utilisateurs.');
                showToast('Erreur de chargement des utilisateurs','error');
            }
        }

        async function loadTransactions() {
            const el = document.getElementById('transactions-list');
            showLoader(el);
            try {
                let txs = txsCache;
                if (!txs) {
                    const res = await fetch('http://localhost:8000/api/v1/transactions');
                    if (!res.ok) throw new Error('API');
                    txs = await res.json();
                    if (!Array.isArray(txs) && txs.items) txs = txs.items;
                    txsCache = txs;
                }
                renderTable(el, [
                    {key:'numero_transaction',label:'Numéro'},
                    {key:'client_id',label:'Client'},
                    {key:'service_id',label:'Service'},
                    {key:'montant_envoye',label:'Montant envoyé'},
                    {key:'devise_source',label:'Devise source'},
                    {key:'montant_recu',label:'Montant reçu'},
                    {key:'devise_destination',label:'Devise dest.'},
                    {key:'statut',label:'Statut'}
                ], txs, 'Aucune transaction.');
            } catch {
                showError(el, 'Erreur de chargement des transactions.');
                showToast('Erreur de chargement des transactions','error');
            }
        }

        async function loadServices() {
            const el = document.getElementById('services-list');
            showLoader(el);
            try {
                let svcs = svcsCache;
                if (!svcs) {
                    const res = await fetch('http://localhost:8000/api/v1/services');
                    if (!res.ok) throw new Error('API');
                    svcs = await res.json();
                    if (!Array.isArray(svcs) && svcs.items) svcs = svcs.items;
                    svcsCache = svcs;
                }
                renderTable(el, [
                    {key:'nom',label:'Nom'},
                    {key:'description',label:'Description'},
                    {key:'commission_rate',label:'Commission (%)'},
                    {key:'is_active',label:'Actif'}
                ], svcs, 'Aucun service.');
            } catch {
                showError(el, 'Erreur de chargement des services.');
                showToast('Erreur de chargement des services','error');
            }
        }

        async function loadTaux() {
            const el = document.getElementById('taux-list');
            showLoader(el);
            try {
                let taux = tauxCache;
                if (!taux) {
                    const res = await fetch('http://localhost:8000/api/v1/taux');
                    if (!res.ok) throw new Error('API');
                    taux = await res.json();
                    if (!Array.isArray(taux) && taux.items) taux = taux.items;
                    tauxCache = taux;
                }
                renderTable(el, [
                    {key:'devise_source',label:'Devise source'},
                    {key:'devise_destination',label:'Devise destination'},
                    {key:'taux',label:'Taux'},
                    {key:'date_effective',label:'Date effective'},
                    {key:'is_active',label:'Actif'}
                ], taux, 'Aucun taux de change.');
            } catch {
                showError(el, 'Erreur de chargement des taux de change.');
                showToast('Erreur de chargement des taux de change','error');
            }
        }

        // Par défaut, afficher l'accueil
        Object.values(sections).forEach(sec => sec.style.display = 'none');
        sections.accueil.style.display = '';
    } catch (e) {
        desc.textContent = 'Impossible de contacter l’API.';
        servicesList.innerHTML = '';
        status.textContent = '🔴 API inaccessible';
        status.style.color = '#c62828';
    }
});
