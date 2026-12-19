```{=html}
<figure class="lucid-haloes" aria-labelledby="clump-title">
  <div class="clump-view">
    <div class="clump-kicker">Earlier work · COLOR simulation</div>
    <div id="clump-title">How many clumps does a halo contain?</div>
    <div class="clump-grid">
      <div class="clump-examples">
        <a href="assets/science/color-haloes.png" aria-label="Open the three halo examples at full resolution">
          <img src="assets/science/color-haloes.png" width="2379" height="1937" loading="lazy"
               alt="Projected dark matter density in three example haloes. The filament halo is at upper left, the wall halo at upper right and the void halo below. Smaller bright knots surround each dense centre.">
        </a>
        <div>Three individual haloes of different masses. Bright knots trace concentrations of dark matter.</div>
      </div>
      <div class="clump-chart" hidden>
        <label for="clump-cut">Count clumps at least <strong>9.7%</strong> as massive as their host.</label>
        <input id="clump-cut" type="range" min="0" max="7" step="1" value="6">
        <div class="clump-scale" aria-hidden="true"><span>Include smaller clumps</span><span>Largest only</span></div>
        <div class="clump-heading">Average count per 100 similar hosts</div>
        <div class="clump-bars" aria-hidden="true"></div>
        <div class="clump-scale" aria-hidden="true"><span>0</span><span class="clump-limit"></span></div>
        <div class="visually-hidden" role="status" aria-atomic="true"></div>
      </div>
    </div>
  </div>
  <figcaption>
    <strong>Which clumps we count matters.</strong> Above 9.7% of the host mass, haloes in filaments contained about twice as many clumps as those in voids. Above 0.8%, the excess was about 15%. We compared samples with the same median host mass.
    <details class="clump-data">
      <summary>Measurements, uncertainties and figure credits</summary>
      <p>Each row counts all subhaloes above the indicated fraction of their host’s mass. Values are approximate means per 100 hosts with one standard deviation of bootstrap uncertainty. The samples have a median mass of 10¹¹ <i>h</i>⁻¹ solar masses, about 140 billion solar masses in this simulation.</p>
      <table>
        <caption>Minimum mass as a share of the host mass and mean number of subhaloes per 100 hosts</caption>
        <thead><tr><th scope="col">Cut</th><th scope="col">Filaments</th><th scope="col">Walls</th><th scope="col">Voids</th></tr></thead>
        <tbody>
          <tr><th scope="row">0.8%</th><td>83.8 ± 0.3</td><td>79.6 ± 0.3</td><td>73.2 ± 1.2</td></tr>
          <tr><th scope="row">1.2%</th><td>61.4 ± 0.3</td><td>61.3 ± 0.3</td><td>55.9 ± 1.1</td></tr>
          <tr><th scope="row">1.8%</th><td>40.2 ± 0.2</td><td>41.6 ± 0.2</td><td>36.7 ± 0.9</td></tr>
          <tr><th scope="row">2.8%</th><td>25.3 ± 0.2</td><td>26.9 ± 0.2</td><td>23.3 ± 0.7</td></tr>
          <tr><th scope="row">4.2%</th><td>14.9 ± 0.1</td><td>16.8 ± 0.1</td><td>14.4 ± 0.6</td></tr>
          <tr><th scope="row">6.4%</th><td>8.15 ± 0.09</td><td>9.34 ± 0.10</td><td>5.75 ± 0.36</td></tr>
          <tr><th scope="row">9.7%</th><td>4.45 ± 0.06</td><td>4.33 ± 0.07</td><td>2.24 ± 0.21</td></tr>
          <tr><th scope="row">14.8%</th><td>1.48 ± 0.04</td><td>1.20 ± 0.03</td><td>0.96 ± 0.14</td></tr>
        </tbody>
      </table>
      <p>The graphic uses rounded readings from the upper middle panel of Fig. 2. The bar scale starts at zero and adjusts to the selected threshold. The images in Fig. 1 show more massive hosts.</p>
      <p>© 2025 Feven Markos Hunde, Oliver Newton, Wojciech A. Hellwing, Maciej Bilicki and Krishna Naidoo. Astronomy &amp; Astrophysics 700, A65, reproduced and adapted under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. <a href="https://arxiv.org/pdf/2409.09226v2#page=5">Full mass functions, Fig. 2 (PDF)</a>.</p>
    </details>
  </figcaption>
</figure>
<script defer src="assets/lucid-haloes.js"></script>
```
