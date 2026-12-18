WITH resultados AS (
    SELECT local AS equipo, goles_local AS gf, goles_visitante AS gc
    FROM partidos
    WHERE goles_local IS NOT NULL AND goles_visitante IS NOT NULL
    UNION ALL
    SELECT visitante AS equipo, goles_visitante AS gf, goles_local AS gc
    FROM partidos
    WHERE goles_local IS NOT NULL AND goles_visitante IS NOT NULL
)
SELECT
    equipo AS equipo,
    SUM(CASE WHEN gf > gc THEN 3 WHEN gf = gc THEN 1 ELSE 0 END) AS puntos,
    COUNT(equipo) AS partidos_jugados,
    SUM(CASE WHEN gf > gc THEN 1 ELSE 0 END) AS ganados,
    SUM(CASE WHEN gf = gc THEN 1 ELSE 0 END) AS empatados,
    SUM(CASE WHEN gf < gc THEN 1 ELSE 0 END) AS perdidos,
    SUM(gf) AS goles_favor,
    SUM(gc) AS goles_contra,
    SUM(gf - gc) AS diferencia_goles
FROM resultados
GROUP BY equipo
ORDER BY puntos DESC, diferencia_goles DESC, goles_favor DESC, equipo ASC;
