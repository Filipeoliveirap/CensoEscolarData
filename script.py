import pandas as pd
import sqlite3

NE = {21, 22, 23, 24, 25, 26, 27, 28, 29}

def main():
    csv_path = "microdados.csv"
    conn = sqlite3.connect("censoescolar.db")
    cur = conn.cursor()

    for chunk in pd.read_csv(csv_path, sep=";", dtype=str, chunksize=50000, encoding="latin1"):


        chunk["CO_UF"] = pd.to_numeric(chunk["CO_UF"], errors="coerce")

        chunk = chunk[chunk["CO_UF"].isin(NE)]

        if chunk.empty:
            continue

        chunk["QT_MAT_BAS"] = pd.to_numeric(chunk["QT_MAT_BAS"], errors="coerce").fillna(0).astype(int)
        chunk["QT_MAT_INF"] = pd.to_numeric(chunk["QT_MAT_INF"], errors="coerce").fillna(0).astype(int)
        chunk["QT_MAT_FUND"] = pd.to_numeric(chunk["QT_MAT_FUND"], errors="coerce").fillna(0).astype(int)
        chunk["QT_MAT_MED"] = pd.to_numeric(chunk["QT_MAT_MED"], errors="coerce").fillna(0).astype(int)
        chunk["QT_MAT_PROF"] = pd.to_numeric(chunk["QT_MAT_PROF"], errors="coerce").fillna(0).astype(int)
        chunk["QT_MAT_ESP"] = pd.to_numeric(chunk["QT_MAT_ESP"], errors="coerce").fillna(0).astype(int)

        for _, row in chunk.iterrows():
            cur.execute("""
                INSERT INTO tb_instituicao (
                    codigo, nome, co_uf, co_municipio,
                    qt_mat_bas, qt_mat_inf, qt_mat_fund,
                    qt_mat_med, qt_mat_prof, qt_mat_esp
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                row["CO_ENTIDADE"],
                row["NO_ENTIDADE"],
                int(row["CO_UF"]),
                int(row["CO_MUNICIPIO"]),
                row["QT_MAT_BAS"],
                row["QT_MAT_INF"],
                row["QT_MAT_FUND"],
                row["QT_MAT_MED"],
                row["QT_MAT_PROF"],
                row["QT_MAT_ESP"]
            ))

        conn.commit()

    conn.close()
    print("Importação concluída!")

if __name__ == "__main__":
    main()
