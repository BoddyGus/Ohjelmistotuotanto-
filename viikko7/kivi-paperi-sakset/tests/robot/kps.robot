*** Settings ***
Library    Browser
Suite Setup    New Browser    chromium    headless=True
Suite Teardown    Close Browser
Test Setup    New Context    viewport={'width': 1280, 'height': 900}
Test Teardown    Close Context

*** Variables ***
${BASE URL}    http://127.0.0.1:8000

*** Test Cases ***
Kaksinpeli Kasvattaa Pisteita Ja Paattuu
    New Page    ${BASE URL}
    Get Title    ==    Kivi-paperi-sakset
    Select Options By    id=mode    value    a
    Click    text=Aloita uusi peli
    Select Options By    id=first-move    value    k
    Select Options By    id=second-move    value    s
    Click    id=move-button
    Get Text    id=score    ==    1 - 0
    Select Options By    id=first-move    value    k
    Select Options By    id=second-move    value    s
    Click    id=move-button
    Get Text    id=score    ==    2 - 0
    Select Options By    id=first-move    value    k
    Select Options By    id=second-move    value    s
    Click    id=move-button
    Get Text    id=score    ==    3 - 0
    Get Text    id=message    contains    Peli päättyi
    ${disabled}=    Get Property    id=move-button    disabled
    Should Be True    ${disabled}

Helppo Ja Vaikea Tekoaly Pelaavat
    New Page    ${BASE URL}
    Select Options By    id=mode    value    b
    Click    text=Aloita uusi peli
    Select Options By    id=first-move    value    k
    Click    id=move-button
    Get Text    id=message    contains    Tietokone valitsi
    Click    text=Aloita uusi peli
    Select Options By    id=mode    value    c
    Click    text=Aloita uusi peli
    Select Options By    id=first-move    value    k
    Click    id=move-button
    Get Text    id=message    contains    Tietokone valitsi
