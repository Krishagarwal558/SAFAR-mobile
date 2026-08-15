const $=id=>document.getElementById(id), unknown=v=>v===null||v===undefined?'UNKNOWN':v;
function list(label, value){return `<dt>${label}</dt><dd>${unknown(value)}</dd>`}
function render(s){$('hazard').textContent=s.hazard?'YES':'NO';$('risk').textContent=s.risk;$('decision').textContent=s.decision;
 const l=s.lead||{};$('lead').innerHTML=list('Track ID',l.track_id)+list('Class',l.class_name)+list('Path',l.path_relevance)+list('Traffic',l.traffic_state)+list('Motion',l.apparent_motion);
 $('physical').innerHTML=list('Distance',s.distance_m)+list('Ego speed',s.ego_speed_kmh)+list('Closing speed',s.closing_speed_kmh)+list('TTC',s.ttc_seconds);$('reason').textContent=s.reason||'—';
 $('tracks').innerHTML=(s.tracks||[]).length?s.tracks.map(t=>`<article><b>#${unknown(t.track_id)} ${unknown(t.class_name)}</b><span>${unknown(t.path_relevance)} · ${unknown(t.traffic_state)}</span></article>`).join(''):'No active tracks';}
function connect(){const ws=new WebSocket(`${location.protocol==='https:'?'wss':'ws'}://${location.host}/ws`);ws.onopen=()=>{$('server-status').textContent='● SERVER ONLINE';$('server-status').className='status online'};ws.onmessage=e=>render(JSON.parse(e.data));ws.onclose=()=>{$('server-status').textContent='● SERVER OFFLINE';$('server-status').className='status offline';setTimeout(connect,1500)}}connect();
