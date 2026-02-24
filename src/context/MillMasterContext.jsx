import React, { createContext, useContext, useState, useEffect, useMemo } from 'react';

const MillMasterContext = createContext();

export const useMillMaster = () => useContext(MillMasterContext);

export const MillMasterProvider = ({ children }) => {
    // ── MillMaster Industrial Logic Simulator ──────────────────────────
    const [metrics, setMetrics] = useState({
        input: {
            crushRate: 285.5,
            totalCane: 4021,
            polPercent: 13.20,
            brixPercent: 15.40,
        },
        processes: {
            millingLoad: 82.4,
            clarificationpH: 6.8,
            boilerPressure: 64.5,
            crystallizerBrix: 84.5
        },
        health: {
            automationIndex: 91.4,
            healthIndex: 94.2,
            energyUsage: 1987.3
        },
        derived: {
            sugarProduced: 452.8,
            recoveryRate: 88.4,
            dailyRevenue: 58500,
            maintenanceSavings: 12450
        }
    });

    useEffect(() => {
        const tick = setInterval(() => {
            setMetrics(prev => {
                const newCrushRate = +(prev.input.crushRate + (Math.random() * 4 - 2)).toFixed(1);
                return {
                    ...prev,
                    input: {
                        ...prev.input,
                        crushRate: newCrushRate,
                        totalCane: prev.input.totalCane + (Math.random() > 0.5 ? 1 : 0),
                        polPercent: +(prev.input.polPercent + (Math.random() * 0.1 - 0.05)).toFixed(2),
                    },
                    processes: {
                        ...prev.processes,
                        millingLoad: +(prev.processes.millingLoad + (Math.random() * 2 - 1)).toFixed(1),
                        boilerPressure: +(prev.processes.boilerPressure + (Math.random() * 1 - 0.5)).toFixed(1),
                    },
                    health: {
                        ...prev.health,
                        energyUsage: +(prev.health.energyUsage + (Math.random() * 5 - 2.5)).toFixed(1),
                    },
                    derived: {
                        ...prev.derived,
                        dailyRevenue: prev.derived.dailyRevenue + Math.floor(Math.random() * 10),
                        sugarProduced: +(prev.derived.sugarProduced + (Math.random() * 0.1)).toFixed(1),
                    }
                };
            });
        }, 3000);

        return () => clearInterval(tick);
    }, []);

    const value = useMemo(() => ({
        metrics
    }), [metrics]);

    return (
        <MillMasterContext.Provider value={value}>
            {children}
        </MillMasterContext.Provider>
    );
};
