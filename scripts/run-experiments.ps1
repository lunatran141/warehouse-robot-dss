param(
    [string]$Experiment = "smoke-test",
    [int]$Threads = 1,
    [ValidateSet("docker", "native")]
    [string]$Engine = "docker",
    [string]$NetLogoHome = "C:\Program Files\NetLogo 7.0.4"
)

$ErrorActionPreference = "Stop"

New-Item -ItemType Directory -Force -Path "experiments/results" | Out-Null

function Invoke-NetLogoExperiment {
    param(
        [string]$ExpName,
        [int]$ExpThreads
    )

    $relOut = "experiments/results/$ExpName.csv"

    if ($Engine -eq "docker") {
        docker compose run --rm -T netlogo `
            /opt/netlogo/netlogo-headless.sh `
            --model /workspace/model/WarehouseRobot.nlogox `
            --setup-file /workspace/experiments/experiments.xml `
            --experiment $ExpName `
            --table "/workspace/$relOut" `
            --threads $ExpThreads

        if ($LASTEXITCODE -ne 0) {
            throw "Docker experiment '$ExpName' failed with exit code $LASTEXITCODE"
        }
    } else {
        $javaExe = Join-Path $NetLogoHome "runtime\bin\java.exe"
        if (-not (Test-Path $javaExe)) {
            $javaExe = "java"
        }
        $jarPath = Join-Path $NetLogoHome "app\netlogo-7.0.4.jar"
        if (-not (Test-Path $jarPath)) {
            throw "Cannot find NetLogo jar at $jarPath"
        }

        & $javaExe `
            "-XX:MaxRAMPercentage=50" `
            "-Dfile.encoding=UTF-8" `
            "-Djava.awt.headless=true" `
            "-Dnetlogo.docs.dir=$NetLogoHome" `
            "-Dnetlogo.models.dir=$(Join-Path $NetLogoHome 'models')" `
            "-Dnetlogo.extensions.dir=$(Join-Path $NetLogoHome 'extensions')" `
            "--add-exports=java.base/java.lang=ALL-UNNAMED" `
            "--add-exports=java.desktop/sun.awt=ALL-UNNAMED" `
            "--add-exports=java.desktop/sun.java2d=ALL-UNNAMED" `
            -classpath $jarPath `
            org.nlogo.headless.Main `
            --model "model/WarehouseRobot.nlogox" `
            --setup-file "experiments/experiments.xml" `
            --experiment $ExpName `
            --table $relOut `
            --threads $ExpThreads

        if ($LASTEXITCODE -ne 0) {
            throw "Native experiment '$ExpName' failed with exit code $LASTEXITCODE"
        }
    }

    Write-Host "Completed: $ExpName -> $relOut"
}

if ($Experiment -eq "all-t11") {
    Invoke-NetLogoExperiment -ExpName "t11-strategy-benchmark" -ExpThreads $Threads
    Invoke-NetLogoExperiment -ExpName "t11-dss-goal-matrix" -ExpThreads $Threads
} else {
    Invoke-NetLogoExperiment -ExpName $Experiment -ExpThreads $Threads
}
