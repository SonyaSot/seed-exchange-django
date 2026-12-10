-- 1. Список партий семян (SELECT, ORDER BY)
SELECT id, owner, crop, variety, quantity FROM seeds ORDER BY crop, variety;
-- 2. Список предложений по идентификатору (SELECT)
SELECT id, seed_id, quantity, wanted_crop, status FROM offers ORDER BY id;
-- 3. Партии с достаточным количеством (WHERE)
SELECT id, crop, variety, quantity FROM seeds WHERE quantity >= 20 ORDER BY quantity DESC;
-- 4. Открытые предложения (WHERE)
SELECT id, seed_id, wanted_crop FROM offers WHERE status = 'open' ORDER BY id;
-- 5. Предложения с описанием семян (JOIN)
SELECT o.id, s.crop, s.variety, s.owner, o.wanted_crop, o.status
FROM offers AS o JOIN seeds AS s ON s.id = o.seed_id ORDER BY o.id;
-- 6. Обмены с исходными культурами (JOIN нескольких таблиц)
SELECT e.id, e.requester, e.status, s.crop AS offered_crop,
 rs.crop AS requester_crop FROM exchanges AS e
JOIN offers AS o ON e.offer_id = o.id
JOIN seeds AS s ON o.seed_id = s.id
JOIN seeds AS rs ON e.requester_seed_id = rs.id ORDER BY e.id;
-- 7. Общая статистика семян (агрегаты)
SELECT COUNT(*) AS batches, COALESCE(SUM(quantity),0) AS total_quantity,
 ROUND(COALESCE(AVG(quantity),0),2) AS average_quantity FROM seeds;
-- 8. Статистика предложений (агрегаты)
SELECT COUNT(*) AS offer_count, COALESCE(SUM(quantity),0) AS offered_total
FROM offers;
-- 9. Количество партий по культурам (GROUP BY)
SELECT crop, COUNT(*) AS batches, SUM(quantity) AS amount
FROM seeds GROUP BY crop ORDER BY crop;
-- 10. Статистика по статусам предложений (GROUP BY)
SELECT status, COUNT(*) AS count_by_status FROM offers
GROUP BY status ORDER BY status;
-- 11. Культуры с общим количеством больше 20 (GROUP BY, HAVING)
SELECT crop, SUM(quantity) AS amount FROM seeds
GROUP BY crop HAVING SUM(quantity) > 20 ORDER BY amount DESC;
-- 12. Ограниченная выборка (LIMIT OFFSET)
SELECT id, crop, variety FROM seeds ORDER BY id LIMIT 5 OFFSET 0;
