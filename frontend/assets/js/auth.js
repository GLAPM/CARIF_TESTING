// =========================================================================
// CAR:IF VIP SHOWROOM CLIENT-SIDE AUTH & USER SESSION MANAGER
// =========================================================================

(function () {
  'use strict';

  function resolveApiBase() {
    if (window.CARIF_API_BASE) {
      return String(window.CARIF_API_BASE).replace(/\/$/, '');
    }
    const loc = window.location;
    if (!loc || loc.protocol === 'file:') {
      return 'http://localhost:8080/api';
    }
    const devPorts = { '5500': 1, '5501': 1, '5173': 1, '3000': 1, '4173': 1 };
    const host = loc.hostname;
    if ((host === 'localhost' || host === '127.0.0.1') && devPorts[loc.port]) {
      return 'http://localhost:8080/api';
    }
    return '/api';
  }

  const API_BASE = resolveApiBase();

  (function ensurePublicHead() {
    if (!document.head) return;
    if (!document.querySelector('link[rel="icon"]')) {
      const icon = document.createElement('link');
      icon.rel = 'icon';
      icon.type = 'image/png';
      icon.href = 'assets/images/logo/logo_web.png';
      document.head.appendChild(icon);
    }
    if (!document.querySelector('meta[name="description"]')) {
      const meta = document.createElement('meta');
      meta.name = 'description';
      meta.content = 'CAR:IF — showroom Porsche và BMW. Xem xe 3D, tính phí lăn bánh và đặt lịch tại Đà Nẵng, Hà Nội, TP.HCM.';
      document.head.appendChild(meta);
    }
  })();
  const GOOGLE_CLIENT_ID = '759764568177-o1viicfkcfmjup70b3lgoc77qe7fmijm.apps.googleusercontent.com';
  const STAFF_ROLES = ['SUPER_ADMIN', 'SALES_CONSULTANT', 'INVENTORY_MANAGER'];

  function getRedirectUrlForRole(role) {
    const normalized = String(role || 'CUSTOMER').toUpperCase();
    return STAFF_ROLES.includes(normalized) ? 'admin.html' : 'index.html';
  }

  function buildAuthSession(user) {
    const role = String((user && user.role) || 'CUSTOMER').toUpperCase();
    const roleTitleMap = {
      SUPER_ADMIN: '👑 Super Admin & SOC Root',
      SALES_CONSULTANT: '💼 Chuyên Viên Sales VIP',
      INVENTORY_MANAGER: '📦 Quản Lý Kho VIN'
    };
    const tierMap = {
      SUPER_ADMIN: 'Ban Quản Trị Hệ Thống',
      SALES_CONSULTANT: 'Khối Kinh Doanh CRM',
      INVENTORY_MANAGER: 'Khối Vận Hành Kho VIN'
    };
    return {
      id: user && user.id,
      name: (user && (user.fullName || user.name || user.email)) || 'Google User',
      fullName: (user && (user.fullName || user.name || user.email)) || 'Google User',
      email: (user && user.email) || '',
      phone: (user && user.phone) || '',
      role: role,
      tier: (user && user.tier) || tierMap[role] || 'Standard Member',
      isLoggedIn: true,
      roleTitle: roleTitleMap[role] || '🏎️ Khách Hàng VIP'
    };
  }

  async function loginWithPassword(email, password) {
    const cleanEmail = String(email || '').trim();
    if (!cleanEmail || !password) {
      throw new Error('Vui lòng nhập đầy đủ Email và Mật khẩu.');
    }
    const res = await fetch(`${API_BASE}/auth/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: cleanEmail,
        password: String(password)
      })
    });
    const data = await res.json().catch(() => ({}));
    if (res.status === 423 || data.locked) {
      const err = new Error(data.message || 'Tài khoản đã bị khóa tự động bởi Trung tâm Giám sát SOC.');
      err.status = 423;
      err.locked = true;
      throw err;
    }
    if (!res.ok) {
      const err = new Error(data.message || 'Tài khoản hoặc mật khẩu không chính xác.');
      err.status = res.status;
      err.failedAttempts = data.failedAttempts;
      err.maxAllowed = data.maxAllowed;
      throw err;
    }
    const authSession = buildAuthSession(data.user || { email: cleanEmail });
    setLoggedInUser(authSession, data.token);
    return {
      token: data.token,
      user: authSession,
      redirectUrl: getRedirectUrlForRole(authSession.role)
    };
  }

  function normalizeVietnamPhone(rawPhone) {
    const cleaned = String(rawPhone || '').trim().replace(/[\s.\-()]+/g, '');
    if (!cleaned || cleaned === '0000000000' || /^(\+?84|0)?0{6,}$/.test(cleaned)) {
      throw new Error('Số điện thoại Việt Nam không hợp lệ (VD: 0901234567 hoặc +84901234567).');
    }
    const match = cleaned.match(/^(?:\+?84|0)([35789]\d{8}|2\d{9})$/);
    if (!match) {
      throw new Error('Số điện thoại Việt Nam không hợp lệ (VD: 0901234567 hoặc +84901234567).');
    }
    return '+84' + match[1];
  }

  async function submitDealerAppointment(payload) {
    const p = payload || {};
    const customerName = String(p.customerName || p.fullName || '').trim();
    const customerEmail = String(p.customerEmail || p.email || '').trim().toLowerCase();
    const normalizedPhone = normalizeVietnamPhone(p.customerPhone || p.phone);
    if (!customerName) {
      throw new Error('Vui lòng nhập họ và tên khách hàng.');
    }
    if (!customerEmail || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(customerEmail)) {
      throw new Error('Vui lòng nhập Email hợp lệ để nhận bảng báo giá lăn bánh.');
    }

    const headers = { 'Content-Type': 'application/json' };
    const token = getToken();
    if (token) {
      headers['Authorization'] = `Bearer ${token}`;
    }

    let rawDate = String(p.appointmentDate || '').trim();
    if (/^\d{2}\/\d{2}\/\d{4}$/.test(rawDate)) {
      const parts = rawDate.split('/');
      rawDate = `${parts[2]}-${parts[1]}-${parts[0]}`;
    }
    if (!rawDate) {
      rawDate = new Date(Date.now() + 86400000).toISOString().split('T')[0];
    }

    const res = await fetch(`${API_BASE}/appointments`, {
      method: 'POST',
      headers,
      body: JSON.stringify({
        carName: String(p.carName || '').trim(),
        modelSlug: String(p.modelSlug || '').trim(),
        customerName,
        customerPhone: normalizedPhone,
        customerEmail,
        appointmentDate: rawDate,
        showroom: String(p.showroom || 'CAR:IF Đà Nẵng – 158 Nguyễn Văn Linh').trim(),
        notes: String(p.notes || '').trim()
      })
    });
    const data = await res.json().catch(() => ({}));
    if (!res.ok) {
      const errMsg = data.message || data.error || `Không thể gửi yêu cầu báo giá & đặt lịch hẹn (HTTP ${res.status}).`;
      const err = new Error(errMsg);
      err.status = res.status;
      throw err;
    }

    const current = getLoggedInUser();
    if (current && (!current.phone || current.phone === '0000000000')) {
      setLoggedInUser({ ...current, phone: data.customerPhone || normalizedPhone });
    }
    return data;
  }

  async function updatePhone(rawPhone) {
    const normalizedPhone = normalizeVietnamPhone(rawPhone);
    const token = getToken();
    if (!token) {
      throw new Error('Vui lòng đăng nhập để cập nhật số điện thoại.');
    }
    const res = await fetch(`${API_BASE}/auth/me/phone`, {
      method: 'PATCH',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
      },
      body: JSON.stringify({ phone: normalizedPhone })
    });
    const data = await res.json().catch(() => ({}));
    if (!res.ok) {
      throw new Error(data.message || 'Không thể cập nhật số điện thoại.');
    }
    const current = getLoggedInUser() || {};
    const authSession = buildAuthSession(data.user || { ...current, phone: data.phone || normalizedPhone });
    setLoggedInUser(authSession);
    return authSession;
  }

  async function sendEmailOtp(email, purpose = 'REGISTER') {
    const cleanEmail = String(email || '').trim().toLowerCase();
    if (!cleanEmail || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(cleanEmail)) {
      throw new Error('Vui lòng nhập địa chỉ Gmail / Email hợp lệ.');
    }
    const res = await fetch(`${API_BASE}/auth/send-email-otp`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email: cleanEmail, purpose })
    });
    const data = await res.json().catch(() => ({}));
    if (!res.ok) {
      const err = new Error(data.message || 'Không thể gửi mã OTP tới email.');
      err.status = res.status;
      throw err;
    }
    return data;
  }

  async function verifyEmailOtp(email, otp) {
    const cleanEmail = String(email || '').trim().toLowerCase();
    const cleanOtp = String(otp || '').trim();
    if (!/^\d{6}$/.test(cleanOtp)) {
      throw new Error('Mã OTP phải gồm đúng 6 chữ số.');
    }
    const res = await fetch(`${API_BASE}/auth/verify-email-otp`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email: cleanEmail, otp: cleanOtp })
    });
    const data = await res.json().catch(() => ({}));
    if (!res.ok || !data.verified) {
      const err = new Error(data.message || 'Mã OTP không chính xác hoặc đã hết hạn.');
      err.status = res.status;
      throw err;
    }
    return data;
  }

  async function resetPasswordWithOtp(email, otp, newPassword) {
    const cleanEmail = String(email || '').trim().toLowerCase();
    const cleanOtp = String(otp || '').trim();
    if (!cleanEmail || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(cleanEmail)) {
      throw new Error('Vui lòng nhập địa chỉ Email hợp lệ.');
    }
    if (!/^\d{6}$/.test(cleanOtp)) {
      throw new Error('Mã OTP phải gồm đúng 6 chữ số.');
    }
    if (!newPassword || String(newPassword).length < 6) {
      throw new Error('Mật khẩu mới phải có tối thiểu 6 ký tự.');
    }
    const res = await fetch(`${API_BASE}/auth/reset-password`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: cleanEmail,
        otp: cleanOtp,
        newPassword: String(newPassword)
      })
    });
    const data = await res.json().catch(() => ({}));
    if (!res.ok) {
      const err = new Error(data.message || 'Không thể đặt lại mật khẩu.');
      err.status = res.status;
      throw err;
    }
    return data;
  }

  async function registerAccount(fullName, email, phone, password, otp = '') {
    const normalizedPhone = normalizeVietnamPhone(phone);
    const res = await fetch(`${API_BASE}/auth/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        fullName: String(fullName || '').trim(),
        email: String(email || '').trim(),
        phone: normalizedPhone,
        password: String(password || ''),
        otp: String(otp || '').trim()
      })
    });
    const data = await res.json().catch(() => ({}));
    if (!res.ok) {
      const err = new Error(data.message || 'Không thể đăng ký tài khoản. Email có thể đã tồn tại trong hệ thống.');
      err.status = res.status;
      throw err;
    }
    const userPayload = data.user || {
      id: data.id,
      fullName: String(fullName || '').trim(),
      email: data.email || String(email || '').trim(),
      phone: String(phone || '').trim(),
      role: data.role || 'CUSTOMER',
      tier: 'Standard Member'
    };
    const authSession = buildAuthSession(userPayload);
    if (data.token) {
      setLoggedInUser(authSession, data.token);
    } else {
      setLoggedInUser(authSession);
    }
    return {
      token: data.token || '',
      user: authSession,
      message: data.message || 'Đăng ký tài khoản thành công.',
      redirectUrl: getRedirectUrlForRole(authSession.role)
    };
  }

  async function loginWithGoogle(idToken) {
    if (!idToken) {
      throw new Error('Không nhận được mã xác thực Google (credential).');
    }
    const res = await fetch(`${API_BASE}/auth/google`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ idToken })
    });
    const data = await res.json().catch(() => ({}));
    if (res.status === 423 || data.locked) {
      const err = new Error(data.message || 'Tài khoản đã bị khóa tự động bởi Trung tâm Giám sát SOC.');
      err.status = 423;
      err.locked = true;
      throw err;
    }
    if (!res.ok) {
      const err = new Error(data.message || 'Xác thực Google thất bại.');
      err.status = res.status;
      throw err;
    }
    const authSession = buildAuthSession(data.user || {});
    setLoggedInUser(authSession, data.token);
    return {
      token: data.token,
      user: authSession,
      redirectUrl: getRedirectUrlForRole(authSession.role)
    };
  }

  // 1. Storage & Token Helpers
  function getToken() {
    try {
      return localStorage.getItem('carif_token') || sessionStorage.getItem('carif_token') || '';
    } catch (e) {
      return '';
    }
  }

  function setToken(token) {
    try {
      if (token) {
        localStorage.setItem('carif_token', token);
        sessionStorage.setItem('carif_token', token);
      } else {
        localStorage.removeItem('carif_token');
        sessionStorage.removeItem('carif_token');
      }
    } catch (e) {}
  }

  function getLoggedInUser() {
    try {
      const raw = localStorage.getItem('carif_user') || localStorage.getItem('carif_auth') || sessionStorage.getItem('carif_auth');
      if (!raw) return null;
      const user = JSON.parse(raw);
      if (user && (user.isLoggedIn || user.email)) {
        user.isLoggedIn = true;
        user.name = user.fullName || user.name || user.email;
        user.fullName = user.name;
        user.role = (user.role || 'CUSTOMER').toUpperCase();
        return user;
      }
    } catch (e) {
      console.warn('Error reading user session:', e);
    }
    return null;
  }

  function setLoggedInUser(userData, token) {
    try {
      const normalized = {
        ...userData,
        isLoggedIn: true,
        fullName: userData.fullName || userData.name || userData.email,
        name: userData.fullName || userData.name || userData.email,
        role: (userData.role || 'CUSTOMER').toUpperCase(),
        tier: userData.tier || (userData.role === 'SUPER_ADMIN' ? 'Ban Quản Trị Hệ Thống' : 'VIP Platinum Member')
      };
      if (token) setToken(token);
      localStorage.setItem('carif_user', JSON.stringify(normalized));
      localStorage.setItem('carif_auth', JSON.stringify(normalized));
      sessionStorage.setItem('carif_auth', JSON.stringify(normalized));
      localStorage.setItem('carif_admin_role', normalized.role);
      sessionStorage.setItem('carif_admin_role', normalized.role);
      renderNavAuthState();
    } catch (e) {
      console.error('Error saving carif_user:', e);
    }
  }

  function logoutUser(silent = false) {
    try {
      const activeToken = getToken();
      if (activeToken) {
        fetch(`${API_BASE}/auth/logout`, {
          method: 'POST',
          headers: { 'Authorization': `Bearer ${activeToken}` },
          keepalive: true
        }).catch(() => {});
      }

      localStorage.removeItem('carif_token');
      localStorage.removeItem('carif_user');
      localStorage.removeItem('carif_auth');
      localStorage.removeItem('carif_admin_role');
      sessionStorage.removeItem('carif_token');
      sessionStorage.removeItem('carif_auth');
      sessionStorage.removeItem('carif_admin_role');

      document.querySelectorAll('#navStaffPortalLink, #navUserMenuContainer, #navUserAuthWrapper').forEach(el => el.remove());
      renderNavAuthState();
      if (!silent) {
        showToast('Đã đăng xuất tài khoản CAR:IF. Hẹn gặp lại quý khách!');
      }
    } catch (e) {
      console.error('Error during logout:', e);
    }
  }

  async function verifySession() {
    const token = getToken();
    if (!token) return null;
    try {
      const res = await fetch(`${API_BASE}/auth/me`, {
        headers: { 'Authorization': `Bearer ${token}` }
      });
      if (res.status === 401 || res.status === 403) {
        logoutUser(true);
        return null;
      }
      if (!res.ok) return null;
      const data = await res.json();
      if (data && data.authenticated) {
        setLoggedInUser({
          id: data.id,
          fullName: data.fullName,
          email: data.email,
          phone: data.phone || '',
          role: data.role,
          tier: data.tier
        });
        return getLoggedInUser();
      }
      return null;
    } catch (e) {
      return getLoggedInUser();
    }
  }

  // Helper: Extract short display name and initial
  function formatUserNames(rawName) {
    if (!rawName) return { displayName: 'VIP Member', initial: 'V' };
    const clean = rawName.trim();
    if (clean.includes('@')) {
      const uname = clean.split('@')[0];
      const capitalized = uname.charAt(0).toUpperCase() + uname.slice(1);
      return { displayName: capitalized, initial: capitalized.charAt(0).toUpperCase() };
    }
    const parts = clean.split(/\s+/);
    let displayName = clean;
    if (parts.length > 2) {
      displayName = parts.slice(-2).join(' ');
    }
    const initial = parts[parts.length - 1].charAt(0).toUpperCase() || 'V';
    return { displayName, initial };
  }

  // 2. Render Navigation State
  function renderNavAuthState() {
    // Luôn dọn dẹp các element cũ để tránh bị trùng lặp button
    document.querySelectorAll('#navStaffPortalLink, #navUserMenuContainer, #navUserAuthWrapper').forEach(el => el.remove());

    const user = getLoggedInUser();
    const authBtn = document.querySelector('a[href="login.html"], [data-nav-auth-btn]');

    if (user && user.name) {
      const { displayName, initial } = formatUserNames(user.name);
      const fullName = user.name || displayName;
      const email = user.email || (user.phone ? `SĐT: ${user.phone}` : 'vip.client@carif.vn');
      const tier = user.tier || 'VIP Platinum Member';

      // Nút truy cập nhanh dành cho 3 vai trò nhân sự Back-Office CAR:IF
      const userRole = (user.role || 'CUSTOMER').toUpperCase();
      const isStaff = ['SUPER_ADMIN', 'SALES_CONSULTANT', 'INVENTORY_MANAGER'].includes(userRole);
      const staffBadgeLabel = userRole === 'SUPER_ADMIN'
        ? '👑 Quản Trị ERP & SOC'
        : userRole === 'SALES_CONSULTANT'
          ? '💼 Sales CRM Portal'
          : '📦 Kho VIN Portal';
      const staffBadge = isStaff ? `
        <a href="admin.html" id="navStaffPortalLink" class="hidden sm:inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-700 hover:to-indigo-700 text-white text-xs font-bold shadow-md shadow-blue-500/20 transition-all duration-200 hover:scale-105">
          <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"/></svg>
          <span>${staffBadgeLabel}</span>
        </a>
      ` : '';

      // Bao bọc cả Staff Badge và User Profile trong 1 wrapper duy nhất
      const fullWrapperHtml = `
        <div id="navUserAuthWrapper" class="inline-flex items-center gap-2 select-none">
          ${staffBadge}
          <div id="navUserMenuContainer" class="relative inline-block text-left z-50">
            <button id="navUserMenuBtn" type="button" aria-haspopup="true" aria-expanded="false"
              class="inline-flex items-center gap-2 pl-1.5 pr-3 py-1 rounded-full bg-neutral-100 dark:bg-white/10 hover:bg-neutral-200 dark:hover:bg-white/15 transition border border-neutral-300 dark:border-white/15 shadow-sm cursor-pointer select-none">
              <!-- Avatar Initials with Gold VIP Ring -->
              <div class="w-6 h-6 rounded-full bg-black dark:bg-white text-white dark:text-black flex items-center justify-center text-[10px] font-black uppercase ring-1.5 ring-amber-400">
                <span>${initial}</span>
              </div>
              <!-- Name -->
              <span class="text-xs font-bold text-black dark:text-white max-w-[120px] sm:max-w-[140px] truncate">
                ${displayName}
              </span>
              <!-- Gold VIP Star -->
              <svg class="w-3.5 h-3.5 text-amber-500 fill-current" viewBox="0 0 20 20">
                <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z"/>
              </svg>
              <!-- Chevron -->
              <svg id="navUserChevron" class="w-3 h-3 text-neutral-400 transition-transform duration-200" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
              </svg>
            </button>

            <!-- Dropdown Menu -->
            <div id="navUserDropdown" class="hidden absolute right-0 mt-2 w-64 rounded-2xl bg-white dark:bg-[#12141C] border border-neutral-200 dark:border-white/10 shadow-2xl p-2 z-50">
              <div class="px-3 py-2.5 border-b border-neutral-100 dark:border-white/10">
                <div class="text-[10px] font-bold text-neutral-400 uppercase tracking-widest">Hồ Sơ Chủ Xe VIP</div>
                <div class="text-xs font-bold text-black dark:text-white truncate mt-0.5">${fullName}</div>
                <div class="text-[11px] text-neutral-400 truncate">${email}</div>
                <div class="mt-2 inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full bg-amber-500/10 text-amber-500 text-[10px] font-bold">
                  <span>★ ${tier}</span>
                </div>
              </div>

              <div class="py-1.5 text-xs text-neutral-700 dark:text-neutral-200">
                <a href="fleet.html" class="flex items-center gap-2.5 px-3 py-2 rounded-xl hover:bg-neutral-100 dark:hover:bg-white/5 transition">
                  <svg class="w-3.5 h-3.5 text-neutral-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10" />
                  </svg>
                  <span>Bộ Sưu Tập Xe Đang Quan Tâm</span>
                </a>
                <a href="brand_porsche.html" class="flex items-center gap-2.5 px-3 py-2 rounded-xl hover:bg-neutral-100 dark:hover:bg-white/5 transition">
                  <svg class="w-3.5 h-3.5 text-rose-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z" />
                  </svg>
                  <span>Dòng Xe Porsche (911 GT3 RS)</span>
                </a>
                <a href="brand_bmw.html" class="flex items-center gap-2.5 px-3 py-2 rounded-xl hover:bg-neutral-100 dark:hover:bg-white/5 transition">
                  <svg class="w-3.5 h-3.5 text-sky-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 3v4M3 5h4m-4 8h18M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
                  </svg>
                  <span>Dòng Xe BMW (M Power & i Luxury)</span>
                </a>
              </div>

              ${isStaff ? `
                <div class="py-1 border-t border-neutral-100 dark:border-white/10">
                  <a href="admin.html" class="flex items-center gap-2.5 px-3 py-2 rounded-xl text-xs font-bold text-white bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-700 hover:to-indigo-700 shadow-sm transition">
                    <svg class="w-3.5 h-3.5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"/></svg>
                    <span>${staffBadgeLabel}</span>
                  </a>
                </div>
              ` : ''}

              <div class="pt-1 border-t border-neutral-100 dark:border-white/10">
                <button id="btnLogoutUser" type="button" class="w-full text-left flex items-center gap-2 px-3 py-2 rounded-xl text-xs font-bold text-rose-500 hover:bg-rose-50 dark:hover:bg-rose-950/20 transition cursor-pointer">
                  <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1" />
                  </svg>
                  <span>Đăng Xuất Tài Khoản</span>
                </button>
              </div>
            </div>
          </div>
        </div>
      `;

      if (authBtn) {
        authBtn.insertAdjacentHTML('beforebegin', fullWrapperHtml);
        authBtn.classList.add('hidden');
        authBtn.style.display = 'none';
      }

      // Bind dropdown toggle & logout
      bindUserMenuEvents();
      if (typeof window.refreshMobileNavAuth === 'function') {
        window.refreshMobileNavAuth();
      }
    } else {
      // Chưa đăng nhập: hiển thị lại nút Đăng Nhập
      if (authBtn) {
        authBtn.classList.remove('hidden');
        authBtn.style.display = '';
        authBtn.textContent = (localStorage.getItem('dream_drive_lang') === 'en') ? 'Sign In' : 'Đăng Nhập';
      }
      if (typeof window.refreshMobileNavAuth === 'function') {
        window.refreshMobileNavAuth();
      }
    }
  }

  function bindUserMenuEvents() {
    const btn = document.getElementById('navUserMenuBtn');
    const dropdown = document.getElementById('navUserDropdown');
    const chevron = document.getElementById('navUserChevron');
    const logoutBtn = document.getElementById('btnLogoutUser');

    if (btn && dropdown) {
      btn.onclick = function (e) {
        e.stopPropagation();
        const isHidden = dropdown.classList.contains('hidden');
        if (isHidden) {
          dropdown.classList.remove('hidden');
          if (chevron) chevron.classList.add('rotate-180');
        } else {
          dropdown.classList.add('hidden');
          if (chevron) chevron.classList.remove('rotate-180');
        }
      };

      document.addEventListener('click', function (e) {
        if (!btn.contains(e.target) && !dropdown.contains(e.target)) {
          dropdown.classList.add('hidden');
          if (chevron) chevron.classList.remove('rotate-180');
        }
      });
    }

    if (logoutBtn) {
      logoutBtn.onclick = function (e) {
        e.preventDefault();
        e.stopPropagation();
        logoutUser();
      };
    }
  }

  function showToast(msg) {
    let toast = document.getElementById('carifGlobalToast');
    if (!toast) {
      toast = document.createElement('div');
      toast.id = 'carifGlobalToast';
      toast.className = 'fixed bottom-6 right-6 z-50 px-5 py-3 rounded-2xl bg-black dark:bg-white text-white dark:text-black text-xs font-bold shadow-2xl flex items-center gap-2 transform translate-y-10 opacity-0 transition-all duration-300 pointer-events-none';
      document.body.appendChild(toast);
    }
    toast.textContent = msg;
    toast.classList.remove('translate-y-10', 'opacity-0');
    setTimeout(() => {
      toast.classList.add('translate-y-10', 'opacity-0');
    }, 2800);
  }

  // Expose to window for login.html, signup.html & admin.html
  window.CarifAuth = {
    API_BASE,
    GOOGLE_CLIENT_ID,
    getToken,
    setToken,
    getUser: getLoggedInUser,
    setUser: setLoggedInUser,
    logout: logoutUser,
    verifySession,
    login: loginWithPassword,
    register: registerAccount,
    loginWithGoogle,
    sendEmailOtp,
    verifyEmailOtp,
    resetPasswordWithOtp,
    normalizeVietnamPhone,
    updatePhone,
    submitDealerAppointment,
    getRedirectUrlForRole,
    render: renderNavAuthState,
    toast: showToast
  };

  // Auto initialize on DOM ready
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', renderNavAuthState);
  } else {
    renderNavAuthState();
  }

  // Cross-tab synchronization
  window.addEventListener('storage', function (e) {
    if (e.key === 'carif_user' || e.key === 'carif_auth') {
      renderNavAuthState();
    }
  });

})();
