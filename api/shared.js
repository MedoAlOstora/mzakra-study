/* GET /api/shared?action=leaderboard&examKey=... — forwards the query string to
   the مذاكرة Apps Script web app. URL comes from MZ_BACKEND_URL. */
const BACKEND = process.env.MZ_BACKEND_URL || '';

module.exports = async function handler(req, res) {
  res.setHeader('content-type', 'application/json; charset=utf-8');
  res.setHeader('cache-control', 'no-store');
  if (!BACKEND) {
    res.statusCode = 503;
    res.end(JSON.stringify({ error: { code: 'NOT_CONFIGURED', message: 'لم يُضبط عنوان الخادم بعد.' } }));
    return;
  }
  const qs = (req.url || '').split('?')[1] || '';
  try {
    const upstream = await fetch(BACKEND + (qs ? '?' + qs : ''), { method: 'GET', redirect: 'follow' });
    const text = await upstream.text();
    res.statusCode = 200;
    res.end(text);
  } catch (err) {
    res.statusCode = 502;
    res.end(JSON.stringify({ error: { code: 'OFFLINE', message: 'تعذر الاتصال بالخادم. تحقق من الإنترنت وحاول مرة أخرى.' } }));
  }
};
