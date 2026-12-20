```{=html}
<figure class="gravity-growth" id="gravity-growth" aria-labelledby="growth-title">
  <div class="growth-view">
    <div class="clump-kicker">Linear theory · Today</div>
    <div id="growth-title">How much faster does structure grow?</div>
    <p>Imagine a wave of slightly denser and less dense regions. Change the distance between crests. The bars show the increase in the growth rate of this density contrast relative to GR.</p>
    <fieldset>
      <legend>Approximate wavelength in light-years</legend>
      <div class="growth-choices">
        <label><input type="radio" name="growth-scale" value="short"> 100 million</label>
        <label><input type="radio" name="growth-scale" value="medium" checked> 300 million</label>
        <label><input type="radio" name="growth-scale" value="long"> 1 billion</label>
      </div>
    </fieldset>
    <div class="growth-axis" aria-hidden="true"><span>0%</span><span>5%</span><span>10%</span><span>15%</span></div>
    <div class="growth-samples" aria-live="polite" aria-atomic="true">
      <div class="growth-sample short">
        <div class="growth-wavelength">About 100 million light-years</div>
        <dl aria-label="Increase in the linear growth rate relative to GR">
          <div class="growth-row"><dt>F6</dt><dd><span class="growth-bar" aria-hidden="true" style="--increase:6.3"></span><span>+6.3%</span></dd></div>
          <div class="growth-row"><dt>F5</dt><dd><span class="growth-bar" aria-hidden="true" style="--increase:15.2"></span><span>+15.2%</span></dd></div>
          <div class="growth-row"><dt>N5</dt><dd><span class="growth-bar" aria-hidden="true" style="--increase:1.8"></span><span>+1.8%</span></dd></div>
          <div class="growth-row"><dt>N1</dt><dd><span class="growth-bar" aria-hidden="true" style="--increase:6.5"></span><span>+6.5%</span></dd></div>
        </dl>
        <p>At this shorter wavelength, F5 gives the largest increase. Even F6 now comes close to N1.</p>
      </div>
      <div class="growth-sample medium">
        <div class="growth-wavelength">About 300 million light-years</div>
        <dl aria-label="Increase in the linear growth rate relative to GR">
          <div class="growth-row"><dt>F6</dt><dd><span class="growth-bar" aria-hidden="true" style="--increase:1.0"></span><span>+1.0%</span></dd></div>
          <div class="growth-row"><dt>F5</dt><dd><span class="growth-bar" aria-hidden="true" style="--increase:6.8"></span><span>+6.8%</span></dd></div>
          <div class="growth-row"><dt>N5</dt><dd><span class="growth-bar" aria-hidden="true" style="--increase:1.8"></span><span>+1.8%</span></dd></div>
          <div class="growth-row"><dt>N1</dt><dd><span class="growth-bar" aria-hidden="true" style="--increase:6.5"></span><span>+6.5%</span></dd></div>
        </dl>
        <p>F5 and N1 both raise the growth rate by about 6–7%. Do they still agree at a wavelength of a billion light-years?</p>
      </div>
      <div class="growth-sample long">
        <div class="growth-wavelength">About 1 billion light-years</div>
        <dl aria-label="Increase in the linear growth rate relative to GR">
          <div class="growth-row"><dt>F6</dt><dd><span class="growth-bar" aria-hidden="true" style="--increase:0.1"></span><span>+0.1%</span></dd></div>
          <div class="growth-row"><dt>F5</dt><dd><span class="growth-bar" aria-hidden="true" style="--increase:0.9"></span><span>+0.9%</span></dd></div>
          <div class="growth-row"><dt>N5</dt><dd><span class="growth-bar" aria-hidden="true" style="--increase:1.8"></span><span>+1.8%</span></dd></div>
          <div class="growth-row"><dt>N1</dt><dd><span class="growth-bar" aria-hidden="true" style="--increase:6.5"></span><span>+6.5%</span></dd></div>
        </dl>
        <p>F5 now comes within 1% of GR. N1 still gives a 6.5% increase. Its linear growth rate is the same at all three wavelengths.</p>
      </div>
    </div>
  </div>
  <figcaption>Approximate values for the present-day linear growth rate increase, read from <a href="https://arxiv.org/pdf/1811.09197v1#page=3">Fig. 1, right panel (PDF)</a> of <a href="https://doi.org/10.1093/mnras/stz516">Hernández-Aguayo et al. (2019)</a>.</figcaption>
  <details>
    <summary>How is the growth rate calculated?</summary>
    <p>The growth rate <span class="gravity-symbol"><i>f</i> = d ln <i>D</i> / d ln <i>a</i></span> tells us how quickly a small density contrast grows as the Universe expands. Here <i>D</i> is the linear growth factor and <i>a</i> is the cosmic scale factor. The chart shows <span class="gravity-symbol">100 × (<i>f</i><sub>model</sub> / <i>f</i><sub>GR</sub> − 1)</span> at redshift zero.</p>
    <p>From shortest to longest wavelength, the wavenumbers are <i>k</i> = 0.30, 0.10 and 0.03 <i>h</i> Mpc⁻¹. We converted them to light-years using λ = 2π/<i>k</i> and <i>h</i> = 0.697. Linear theory describes small density variations. Once matter clumps into haloes, nonlinear growth and screening also affect the motions we measure.</p>
  </details>
</figure>
```
