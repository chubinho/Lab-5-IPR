const express = require('express');
const path = require('path');
const axios = require('axios');

const app = express();
const PORT = process.env.PORT || 3000;
const BACKEND_URL = process.env.BACKEND_URL || 'http://backend-service:8000';

app.use(express.static(path.join(__dirname, 'public')));

app.get('/api/data', async (req, res) => {
    try {
        const { data } = await axios.get(`${BACKEND_URL}/api/stats`);
        res.json(data);
    } catch (err) {
        res.status(502).json({ error: 'Backend is down' });
    }
});

app.listen(PORT, () => console.log(`🌐 UI running on port ${PORT}`));