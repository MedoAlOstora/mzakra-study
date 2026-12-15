/* POST /api/user — forwards {action, token, payload} to the مذاكرة Apps Script
   web app. The URL comes from the MZ_BACKEND_URL environment variable, so the
   site keeps one origin and the client in assets/js/api.js needs no change. */
const BACKEND = process.env.MZ_BACKEND_URL || '';

module.exports = async function handler(req, res) {
  res.setHeader('content-type', 'application/json; charset=utf-8');
  res.setHeader('cache-control', 'no-store');
  if (!BACKEND) {
    res.statusCode = 503;
    res.end(JSON.stringify({ error: { code: 'NOT_CONFIGURED', message: 'لم يُضبط عنوان الخادم بعد.' } }));
    return;
  }
  if (req.method !== 'POST') {
    res.statusCode = 405;
    res.end(JSON.stringify({ error: { code: 'METHOD', message: 'استخدم POST.' } }));
    return;
  }
  let raw = '';
  if (typeof req.body === 'string') raw = req.body;
  else if (req.body && typeof req.body === 'object') raw = JSON.stringify(req.body);
  if (!raw) {
    const chunks = [];
    for await (const chunk of req) chunks.push(chunk);
    raw = Buffer.concat(chunks).toString('utf8');
  }
  try {
    const upstream = await fetch(BACKEND, {
      method: 'POST',
      headers: { 'content-type': 'text/plain;charset=utf-8' },
      body: raw,
      redirect: 'follow'
    });
    const text = await upstream.text();
    res.statusCode = 200;
    res.end(text);
  } catch (err) {
    res.statusCode = 502;
    res.end(JSON.stringify({ error: { code: 'OFFLINE', message: 'تعذر الاتصال بالخادم. تحقق من الإنترنت وحاول مرة أخرى.' } }));
  }
};
