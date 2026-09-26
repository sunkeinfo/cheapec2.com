# -*- coding: utf-8 -*-
"""Add the WordPress Mail API notification channel alongside Pingram."""
import io

P = r"C:\Users\sunke\Desktop\cheapec2.com\register.html"
with io.open(P, encoding="utf-8") as fh:
    html = fh.read()

old = """  function sendNotification(snap) {
    // Fire-and-forget Pingram email notification (pattern from sample.html).
    fetch('https://api.pingram.io/send', {
      method: 'POST',
      keepalive: true,
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'Authorization': 'Bearer pingram_sk_eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJqdGkiOiJrZXlfOTRjZDJlOGFkOTYwMzU1OTJlOTAzZWI5NmU5ZDg5M2IiLCJ2ZXJzaW9uIjoxLCJhY2NvdW50SWQiOiIwOTdidWx1bGJkamZtOTY5eHJtcmlqaXo0MyIsImtleVR5cGUiOiJzZWNyZXQiLCJlbnZpcm9ubWVudElkIjoiMDk3YnVsdWxiZGpmbTk2OXhybXJpaml6NDMifQ.iNezQ3sgydRwDtWBQsYTITkfM9nEPeV5eS8VXBYYmDg'
      },
      body: JSON.stringify({
        type: 'email',
        to: { email: 'info@cheapec2.com' },
        email: {
          subject: 'New CheapEC2 Registration - ' + snap.name,
          senderName: 'CheapEC2.com',
          senderEmail: 'noreply@pingram.io',
          html: '<h2>New CheapEC2.com Registration</h2>' +
                '<p><strong>Name:</strong> ' + snap.name + '</p>' +
                '<p><strong>Email:</strong> ' + snap.email + '</p>' +
                '<p><strong>Region:</strong> ' + snap.region + '</p>' +
                '<p><strong>Families:</strong> ' + snap.family + '</p>' +
                '<p><strong>Funding:</strong> ' + snap.funding + '</p>' +
                '<p><strong>Budget:</strong> ' + snap.budget + '</p>' +
                '<p><strong>Notes:</strong> ' + snap.notes + '</p>' +
                '<p><strong>Time:</strong> ' + new Date().toISOString() + '</p>'
        }
      })
    })
    .then(function (r) { return r.json(); })
    .then(function (d) { /* notification sent */ })
    .catch(function (e) { /* notification failed - form already succeeded locally */ });
  }"""

new = """  function sendNotification(snap) {
    // 1) WordPress Mail API email notification (fire-and-forget, pattern from sample.html)
    var wpFormData = new FormData();
    wpFormData.append('name', snap.name);
    wpFormData.append('email', snap.email);
    wpFormData.append('plan', snap.family);
    wpFormData.append('location', snap.region);
    wpFormData.append('billing', snap.funding);
    wpFormData.append('price', snap.budget ? '$' + snap.budget + ' / month' : 'Not specified');
    wpFormData.append('message', 'New CheapEC2 Registration\\n\\nName: ' + snap.name +
        '\\nEmail: ' + snap.email +
        '\\nRegion: ' + snap.region +
        '\\nFamilies: ' + snap.family +
        '\\nFunding: ' + snap.funding +
        '\\nBudget: ' + (snap.budget ? '$' + snap.budget : 'Not specified') +
        '\\nNotes: ' + (snap.notes || 'None') +
        '\\n\\nSubmitted at ' + new Date().toUTCString());
    fetch('https://web.awsdo.com/wp-json/my-forms/v1/send/getwireguard-pricing', {
      method: 'POST',
      body: wpFormData,
      keepalive: true
    })
    .then(function (r) { /* WordPress notification sent */ })
    .catch(function (e) { /* WordPress notification failed */ });

    // 2) Pingram API email notification (independent, fire-and-forget, pattern from sample.html)
    fetch('https://api.pingram.io/send', {
      method: 'POST',
      keepalive: true,
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'Authorization': 'Bearer pingram_sk_eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJqdGkiOiJrZXlfOTRjZDJlOGFkOTYwMzU1OTJlOTAzZWI5NmU5ZDg5M2IiLCJ2ZXJzaW9uIjoxLCJhY2NvdW50SWQiOiIwOTdidWx1bGJkamZtOTY5eHJtcmlqaXo0MyIsImtleVR5cGUiOiJzZWNyZXQiLCJlbnZpcm9ubWVudElkIjoiMDk3YnVsdWxiZGpmbTk2OXhybXJpaml6NDMifQ.iNezQ3sgydRwDtWBQsYTITkfM9nEPeV5eS8VXBYYmDg'
      },
      body: JSON.stringify({
        type: 'email',
        to: { email: 'info@cheapec2.com' },
        email: {
          subject: 'New CheapEC2 Registration - ' + snap.name,
          senderName: 'CheapEC2.com',
          senderEmail: 'noreply@pingram.io',
          html: '<h2>New CheapEC2.com Registration</h2>' +
                '<p><strong>Name:</strong> ' + snap.name + '</p>' +
                '<p><strong>Email:</strong> ' + snap.email + '</p>' +
                '<p><strong>Region:</strong> ' + snap.region + '</p>' +
                '<p><strong>Families:</strong> ' + snap.family + '</p>' +
                '<p><strong>Funding:</strong> ' + snap.funding + '</p>' +
                '<p><strong>Budget:</strong> ' + snap.budget + '</p>' +
                '<p><strong>Notes:</strong> ' + snap.notes + '</p>' +
                '<p><strong>Time:</strong> ' + new Date().toISOString() + '</p>'
        }
      })
    })
    .then(function (r) { return r.json(); })
    .then(function (d) { /* notification sent */ })
    .catch(function (e) { /* notification failed - form already succeeded locally */ });
  }"""

assert old in html, "sendNotification anchor not found"
html = html.replace(old, new, 1)
with io.open(P, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(html)
print("ok")
