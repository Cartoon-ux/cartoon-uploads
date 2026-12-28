// ===== SETTINGS =====
const GITHUB = 'Cartoon-ux/cartoon-uploads';
const MADE_FOR_KIDS = 'yes';
// ===================================

const BASE = 'https://raw.githubusercontent.com/' + GITHUB + '/main/';

// Run this ONCE. It asks for your permission, then checks for a new video every hour.
function setup() {
  checkSettings_();
  const me = YouTube.Channels.list('snippet', {mine: true});
  if (!me.items || !me.items.length) throw new Error('This Google account has no YouTube channel.');
  ScriptApp.getProjectTriggers().forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('uploadNext').timeBased().everyHours(1).create();
  Logger.log('Ready. Videos will go to the channel: ' + me.items[0].snippet.title);
}

function checkSettings_() {
  if (GITHUB.indexOf('YOUR-') === 0) throw new Error('Fill in the GITHUB line first.');
  if (!/^(yes|no)$/i.test(MADE_FOR_KIDS)) throw new Error('Type yes or no in the MADE_FOR_KIDS line first.');
}

// Runs every hour. Uploads every waiting video, each one once only.
function uploadNext() {
  checkSettings_();
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(1000)) return;
  try {
    const p = PropertiesService.getScriptProperties();
    const r = UrlFetchApp.fetch(BASE + 'queue.json', {muteHttpExceptions: true});
    if (r.getResponseCode() === 404) { Logger.log('Nothing waiting.'); return; }
    if (r.getResponseCode() !== 200) throw new Error('GitHub answered ' + r.getResponseCode());
    const began = Date.now(), list = order_(JSON.parse(r.getContentText()).videos, began);
    let failed = '';
    for (const v of list) {
      if (p.getProperty('done_' + v.id)) continue;
      if (Date.now() - began > 200000) { Logger.log('Pausing. The next run carries on.'); return; }
      try { if (!uploadOne_(p, v, began)) return; }
      catch (e) {
        // A daily limit stops every video, and each refused try uses up Google's 100 tries a day. So stop here; the next hourly run tries once more.
        if (isLimit_(e.message)) { Logger.log('Daily limit reached at: ' + v.title + '. The next run tries again.\n' + e.message); break; }
        failed += v.title + ': ' + e.message + '\n';               // one bad video must not block the others
      }
    }
    if (failed) throw new Error(failed);
    Logger.log('Still waiting: ' + list.filter(v => !p.getProperty('done_' + v.id)).length);
  } finally { lock.releaseLock(); }
}

function isLimit_(m) { return /uploadLimitExceeded|quotaExceeded|rateLimitExceeded|RATE_LIMIT_EXCEEDED|RESOURCE_EXHAUSTED/.test(m); }

// Videos due in the next 23 hours go first, then late ones (they use the spare uploads), then later days.
function order_(list, now) {
  const rank = v => {
    const h = v.publishAt ? (new Date(v.publishAt).getTime() - now) / 3600000 : 0;
    return h > 0 && h <= 23 ? 0 : h <= 0 ? 1 : 2;
  };
  return list.map((v, i) => [rank(v), i, v]).sort((a, b) => a[0] - b[0] || a[1] - b[1]).map(x => x[2]);
}

// The planned time, or for a late video the next 10 PM in Toronto.
function publishTime_(v, now) {
  if (new Date(v.publishAt).getTime() > now) return v.publishAt;
  const ten = t => Utilities.formatDate(new Date(t), 'America/Toronto', "yyyy-MM-dd'T'22:00:00XXX");
  const today = ten(now);
  return new Date(today).getTime() > now + 600000 ? today : ten(now + 86400000);
}

// Returns true when the video is up, false when time ran out and the next run should carry on.
function uploadOne_(p, v, began) {
  let url = p.getProperty('url_' + v.id), next = 0, done = null;
  if (url) {                                          // carry on with an upload that was interrupted
    const q = put_(url, null, 'bytes */' + v.size), c = q.getResponseCode();
    if (c === 200 || c === 201) done = JSON.parse(q.getContentText());
    else if (c === 308) next = offset_(q);
    else if (c === 404 || c === 410) url = null;
    else throw new Error('YouTube answered ' + c + ': ' + q.getContentText());
  }
  if (!url) { url = start_(v); p.setProperty('url_' + v.id, url); }
  while (!done) {
    if (Date.now() - began > 240000) { Logger.log('Pausing. The next run carries on.'); return false; }
    const i = next / v.partSize;
    if (i !== Math.floor(i)) throw new Error('Unexpected position ' + next);
    const end = Math.min(next + v.partSize, v.size) - 1;
    const blob = UrlFetchApp.fetch(BASE + v.parts[i]).getBlob();
    const q = put_(url, blob, 'bytes ' + next + '-' + end + '/' + v.size), c = q.getResponseCode();
    if (c === 200 || c === 201) done = JSON.parse(q.getContentText());
    else if (c === 308) next = offset_(q);
    else throw new Error('YouTube answered ' + c + ': ' + q.getContentText());
  }
  p.setProperty('done_' + v.id, done.id);             // remembered first, so it can never post twice
  p.deleteProperty('url_' + v.id);
  Logger.log('Uploaded: ' + v.title + ' https://youtu.be/' + done.id);
  if (v.thumbnail) {
    try { YouTube.Thumbnails.set(done.id, UrlFetchApp.fetch(BASE + v.thumbnail).getBlob().setContentType('image/png')); }
    catch (e) { Logger.log('Video is up, but the thumbnail was refused: ' + e.message); }
  }
  return true;
}

function start_(v) {
  const status = {privacyStatus: v.privacy, selfDeclaredMadeForKids: /^yes$/i.test(MADE_FOR_KIDS)};
  if (v.publishAt) { status.privacyStatus = 'private'; status.publishAt = publishTime_(v, Date.now()); }   // goes public by itself at that time
  const r = UrlFetchApp.fetch('https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status', {
    method: 'post', contentType: 'application/json; charset=UTF-8', muteHttpExceptions: true,
    headers: {Authorization: 'Bearer ' + ScriptApp.getOAuthToken(), 'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': String(v.size)},
    payload: JSON.stringify({snippet: {title: v.title, description: v.description, tags: v.tags, categoryId: '1', defaultLanguage: v.language, defaultAudioLanguage: v.language}, status: status})
  });
  if (r.getResponseCode() !== 200) throw new Error('YouTube refused to start: ' + r.getContentText());
  return header_(r, 'location');
}
function put_(url, blob, range) {
  const o = {method: 'put', muteHttpExceptions: true, followRedirects: false, contentType: 'video/mp4',
             headers: {Authorization: 'Bearer ' + ScriptApp.getOAuthToken(), 'Content-Range': range}};
  if (blob) o.payload = blob;
  return UrlFetchApp.fetch(url, o);
}
function offset_(r) { const h = header_(r, 'range'); return h ? Number(h.split('-')[1]) + 1 : 0; }
function header_(r, name) { const h = r.getAllHeaders(); for (const k in h) if (k.toLowerCase() === name) return h[k]; return null; }
