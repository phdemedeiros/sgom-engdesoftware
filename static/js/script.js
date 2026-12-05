document.querySelectorAll('select').forEach((campo) => {
    new TomSelect(campo, {
        create: false,
        allowEmptyOption: true,
        placeholder: 'Digite para pesquisar...',
        searchField: ['text'],
        maxOptions: 100,
        closeAfterSelect: true,
    });
});